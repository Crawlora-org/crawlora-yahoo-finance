require_relative "lib/crawlora/yahoo-finance/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-yahoo-finance"
  spec.version = Crawlora::YahooFinance::VERSION
  spec.summary = "Yahoo Finance API client for Crawlora (39 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Yahoo Finance API. Access quotes, market data, company information, financial statements, calendars, and chart history. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-finance-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-yahoo-finance", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-yahoo-finance/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
