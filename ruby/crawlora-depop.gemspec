require_relative "lib/crawlora/depop/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-depop"
  spec.version = Crawlora::Depop::VERSION
  spec.summary = "Depop API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Depop API. Access fashion listing and seller search, product and seller details, categories, and facets. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=depop-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-depop", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-depop/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
