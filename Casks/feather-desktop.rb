cask "feather-desktop" do
  version "0.171.6"
  sha256 "df3df3068fcbeff2f76c8170d31a7e8f0d4573992fffabac1a5bda3260a4cd7e"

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
