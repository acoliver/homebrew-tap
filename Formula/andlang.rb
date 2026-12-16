class Andlang < Formula
  desc "Andlang compiler and build tools"
  homepage "https://github.com/acoliver/andlang-build"
  version "0.1.0-nightly.20261213.g1ddb3ae8c238"

  on_macos do
    depends_on arch: :arm64
    url "https://github.com/acoliver/andlang-build/releases/download/nightly-20261213-g1ddb3ae8c238/andlang-build-0.1.0-nightly.20261213.g1ddb3ae8c238-macos-arm64.tar.gz"
    sha256 "dd06489e2e77cf6a35c4683557f8d5cbc7a51df4499c2a512b728ceb1b7fff10"
  end

  on_linux do
    depends_on arch: :x86_64
    url "https://github.com/acoliver/andlang-build/releases/download/nightly-20261213-g1ddb3ae8c238/andlang-build-0.1.0-nightly.20261213.g1ddb3ae8c238-linux-x86_64.tar.gz"
    sha256 "e2ae1989eae3c412b3bbb21bca83664b6be721e6572d42c5b28f17ffb8614741"
  end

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
      fn main() {
          println("Hello, world!")
      }
    AND
    assert_equal "Hello, world!", shell_output("#{bin}/andlang run --release").strip
  end
end
