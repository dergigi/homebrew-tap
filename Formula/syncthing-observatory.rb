class SyncthingObservatory < Formula
  include Language::Python::Virtualenv

  desc "Read-only dashboard for a Syncthing swarm"
  homepage "https://github.com/dergigi/syncthing-observatory"
  url "https://github.com/dergigi/syncthing-observatory/archive/refs/tags/v0.5.0.tar.gz"
  sha256 "8f073a22d6d4059b321a8dc808f614edca15e2ec46de519ebebd9b73e9004a87"
  license all_of: ["MIT", "CC-BY-4.0"]

  depends_on "python@3.15"

  def install
    virtualenv_install_with_resources
  end

  test do
    assert_equal "Observatory #{version}", shell_output("#{bin}/syncthing-observatory --version").strip
  end
end
