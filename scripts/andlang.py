"""Generate a tap formula from one immutable andlang-build release."""
import hashlib
from pathlib import Path
import re
import sys
from urllib.request import urlopen


def formula(tag, read):
    if not re.fullmatch(r'v\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?|nightly-\d{8}-g[0-9a-f]{12}', tag):
        raise ValueError('expected a version tag or dated nightly tag')
    base = f'https://github.com/acoliver/andlang-build/releases/download/{tag}'
    sums = read('SHA256SUMS').decode('ascii').splitlines()
    version = tag[1:]
    if tag.startswith('nightly-'):
        _, date, sha = tag.split('-')
        matches = re.findall(rf'  andlang-build-(\d+\.\d+\.\d+-nightly\.{date}\.{sha})-macos-arm64\.tar\.gz$', '\n'.join(sums), re.M)
        if len(matches) != 1:
            raise ValueError('nightly does not match tag')
        version = matches[0]

    def platform(os, arch, target):
        name = f'andlang-build-{version}-{target}.tar.gz'
        digest = hashlib.sha256(read(name)).hexdigest()
        if sums.count(f'{digest}  {name}') != 1:
            raise ValueError(f'checksum mismatch: {name}')
        return f'''  on_{os} do
    depends_on arch: :{arch}
    url "{base}/{name}"
    sha256 "{digest}"
  end'''

    return f'''class Andlang < Formula
  desc "Andlang compiler and build tools"
  homepage "https://github.com/acoliver/andlang-build"
  version "{version}"

{platform('macos', 'arm64', 'macos-arm64')}

{platform('linux', 'x86_64', 'linux-x86_64')}

  def install
    prefix.install "bin", "lib"
  end

  test do
    (testpath/"andlang.toml").write <<~TOML
      [package]
      name = "hello"
      version = "0.1.0"
      edition = "2027"
    TOML
    (testpath/"src/main.and").write <<~AND
      fn main() {{
          println("Hello, world!")
      }}
    AND
    assert_equal "Hello, world!", shell_output("#{{bin}}/andlang run --release").strip
  end
end
'''


if __name__ == '__main__':
    tag, = sys.argv[1:]
    def fetch(name):
        url = f'https://github.com/acoliver/andlang-build/releases/download/{tag}/{name}'
        with urlopen(url, timeout=60) as response:
            return response.read()
    Path('Formula/andlang.rb').write_text(formula(tag, fetch))
