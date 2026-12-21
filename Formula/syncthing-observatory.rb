class SyncthingObservatory < Formula
  include Language::Python::Virtualenv

  desc "Read-only dashboard for a Syncthing swarm"
  homepage "https://github.com/dergigi/syncthing-observatory"
  url "https://github.com/dergigi/syncthing-observatory/archive/refs/tags/v0.2.0.tar.gz"
  sha256 "3431fdc8031394a6ef768ad33f18b2623865e6a268ae4044ee34361d27c8b1ee"
  license all_of: ["MIT", "CC-BY-4.0"]

  depends_on "python@3.15"

  def install
    virtualenv_install_with_resources
  end

  test do
    assert_equal "Observatory #{version}", shell_output("#{bin}/syncthing-observatory --version").strip
  end
end
