class SyncthingObservatory < Formula
  include Language::Python::Virtualenv

  desc "Read-only dashboard for a Syncthing swarm"
  homepage "https://github.com/dergigi/syncthing-observatory"
  url "https://github.com/dergigi/syncthing-observatory/archive/refs/tags/v0.4.0.tar.gz"
  sha256 "2ed9bbb20bbbcae71b4a15746d7e738d7d17d21490d989f75ccea5e5a58e9299"
  license all_of: ["MIT", "CC-BY-4.0"]

  depends_on "python@3.15"

  def install
    virtualenv_install_with_resources
  end

  test do
    assert_equal "Observatory #{version}", shell_output("#{bin}/syncthing-observatory --version").strip
  end
end
