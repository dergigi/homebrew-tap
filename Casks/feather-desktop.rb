cask "feather-desktop" do
  version "0.171.5"
  sha256 "31f604cea0dbf23eb75375a86d0f4cfc2fd6734363cd16e24498c60a4083fe60"

  url "https://github.com/dergigi/feather-desktop/releases/download/v#{version}/Feather-macos-arm64.zip"
  name "Feather Desktop"
  desc "Keyboard-driven Nostr client"
  homepage "https://github.com/dergigi/feather-desktop"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on arch: :arm64
  depends_on macos: :sequoia

  app "Feather.app"
end
