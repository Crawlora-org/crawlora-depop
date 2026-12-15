require "json"
require "net/http"
require "uri"

module Crawlora
  module Depop
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"depop-brands": {"bodyParam": null, "bodyRequired": false, "id": "depop-brands", "method": "GET", "params": [], "path": "/depop/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-categories": {"bodyParam": null, "bodyRequired": false, "id": "depop-categories", "method": "GET", "params": [], "path": "/depop/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-item": {"bodyParam": null, "bodyRequired": false, "id": "depop-item", "method": "GET", "params": [{"description": "Depop item URL slug, e.g. from a search result's id field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "ag_boutique-vintage-mid-rise-bootcut-levi-2476"}], "path": "/depop/item/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-item-similar": {"bodyParam": null, "bodyRequired": false, "id": "depop-item-similar", "method": "GET", "params": [{"description": "Depop item URL slug, e.g. from a search result's id field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "ag_boutique-vintage-mid-rise-bootcut-levi-2476"}, {"description": "Max results per page, 1-150", "in": "query", "name": "limit", "type": "integer", "x-example": 24}, {"description": "Opaque pagination cursor from a previous response's next_cursor field. Omit for the first page.", "in": "query", "name": "after", "type": "string"}], "path": "/depop/item/{slug}/similar", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-search": {"bodyParam": null, "bodyRequired": false, "id": "depop-search", "method": "GET", "params": [{"description": "Free-text keyword search", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "nike jacket"}, {"description": "Minimum listing price in USD", "in": "query", "name": "price_min", "type": "number", "x-example": 15}, {"description": "Maximum listing price in USD", "in": "query", "name": "price_max", "type": "number", "x-example": 50}, {"description": "Comma-separated condition filter: brand_new, used_like_new, used_excellent, used_good, used_fair", "in": "query", "name": "condition", "type": "string", "x-example": "used_excellent,used_good"}, {"description": "Comma-separated colour filter: black, grey, white, brown, tan, cream, yellow, red, burgundy, orange, pink, purple, blue, navy, green, khaki, multi", "in": "query", "name": "colours", "type": "string", "x-example": "black,white"}, {"description": "Restrict results to discounted listings", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Sort order: relevance, price_low_to_high, price_high_to_low", "in": "query", "name": "sort", "type": "string", "x-example": "price_low_to_high"}, {"description": "Depop category slug: tops, bottoms, dresses, coats-jackets, jumpsuit-and-playsuit, suits, footwear, accessories, nightwear, underwear, swim-beach-wear, fancy-dress, sleepsuits-and-bodysuits, bundles, beauty, face-masks, home, tech-accessories, film, art, books-and-magazine, music, party-supplies, sports-equipment-accesories, toys, umbrella. See GET /depop/categories for a machine-readable enumeration with names and subcategories.", "in": "query", "name": "category", "type": "string", "x-example": "tops"}, {"description": "Comma-separated Depop subcategory slug(s), scoped within category. See GET /depop/categories for the full list per category.", "in": "query", "name": "subcategory", "type": "string", "x-example": "tshirts,hoodies"}, {"description": "Department filter: female, male", "in": "query", "name": "gender", "type": "string", "x-example": "female"}, {"description": "Kids-department filter: true restricts results to kids items only, false excludes them, omitted returns both.", "in": "query", "name": "is_kids", "type": "boolean"}, {"description": "Comma-separated Depop internal numeric brand ids. Not documented by Depop -- find a brand's id by browsing its depop.com/brands/<slug>/ page.", "in": "query", "name": "brand_ids", "type": "string", "x-example": "219"}, {"description": "Comma-separated Depop size composite ids (format {size_set_id}.{id}, e.g. \\", "in": "query", "name": "sizes", "type": "string", "x-example": "4.17"}, {"description": "Opaque pagination cursor from a previous response's next_cursor field. Omit for the first page.", "in": "query", "name": "after", "type": "string"}], "path": "/depop/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "colours", "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "subcategory", "type": "string"}, {"in": "query", "name": "gender", "type": "string"}, {"in": "query", "name": "is_kids", "type": "boolean"}, {"in": "query", "name": "brand_ids", "type": "string"}, {"in": "query", "name": "sizes", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-search-facets": {"bodyParam": null, "bodyRequired": false, "id": "depop-search-facets", "method": "GET", "params": [{"description": "Free-text keyword search", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "bandage dress"}], "path": "/depop/search/facets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-search-sellers": {"bodyParam": null, "bodyRequired": false, "id": "depop-search-sellers", "method": "GET", "params": [{"description": "Seller name or username to search for", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "vintage nike"}], "path": "/depop/search-sellers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-shop": {"bodyParam": null, "bodyRequired": false, "id": "depop-shop", "method": "GET", "params": [{"description": "Depop seller username, e.g. from a shop page URL segment", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "villafanashop"}, {"description": "Minimum listing price in USD", "in": "query", "name": "price_min", "type": "number", "x-example": 15}, {"description": "Maximum listing price in USD", "in": "query", "name": "price_max", "type": "number", "x-example": 50}, {"description": "Comma-separated condition filter: brand_new, used_like_new, used_excellent, used_good, used_fair", "in": "query", "name": "condition", "type": "string", "x-example": "used_excellent,used_good"}, {"description": "Comma-separated colour filter: black, grey, white, brown, tan, cream, yellow, red, burgundy, orange, pink, purple, blue, navy, green, khaki, multi", "in": "query", "name": "colours", "type": "string", "x-example": "black,white"}, {"description": "Restrict results to discounted listings", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Sort order: relevance, price_low_to_high, price_high_to_low, recently_listed", "in": "query", "name": "sort", "type": "string", "x-example": "price_low_to_high"}, {"description": "Depop category slug: tops, bottoms, dresses, coats-jackets, jumpsuit-and-playsuit, suits, footwear, accessories, nightwear, underwear, swim-beach-wear, fancy-dress, sleepsuits-and-bodysuits, bundles, beauty, face-masks, home, tech-accessories, film, art, books-and-magazine, music, party-supplies, sports-equipment-accesories, toys, umbrella. See GET /depop/categories for a machine-readable enumeration with names and subcategories.", "in": "query", "name": "category", "type": "string", "x-example": "tops"}, {"description": "Comma-separated Depop subcategory slug(s), scoped within category. See GET /depop/categories for the full list per category.", "in": "query", "name": "subcategory", "type": "string", "x-example": "tshirts"}, {"description": "Department filter: female, male", "in": "query", "name": "gender", "type": "string", "x-example": "male"}, {"description": "Comma-separated Depop size composite ids (format {size_set_id}.{id}, e.g. \\", "in": "query", "name": "sizes", "type": "string", "x-example": "54.4"}], "path": "/depop/shop/{username}", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "colours", "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "subcategory", "type": "string"}, {"in": "query", "name": "gender", "type": "string"}, {"in": "query", "name": "sizes", "type": "string"}], "security": ["ApiKeyAuth"]}, "depop-sizes": {"bodyParam": null, "bodyRequired": false, "id": "depop-sizes", "method": "GET", "params": [], "path": "/depop/sizes", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "depop-suggest": {"bodyParam": null, "bodyRequired": false, "id": "depop-suggest", "method": "GET", "params": [{"description": "Partial search query to autocomplete", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "red corte"}], "path": "/depop/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["depop-brands", "depop-categories", "depop-item", "depop-item-similar", "depop-search", "depop-search-facets", "depop-search-sellers", "depop-shop", "depop-sizes", "depop-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-depop-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('brands') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-brands', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-categories', params, response_type: response_type)
      end
      define_method('item') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-item', params, response_type: response_type)
      end
      define_method('item_similar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-item-similar', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-search', params, response_type: response_type)
      end
      define_method('search_sellers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-search-sellers', params, response_type: response_type)
      end
      define_method('search_facets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-search-facets', params, response_type: response_type)
      end
      define_method('shop') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-shop', params, response_type: response_type)
      end
      define_method('sizes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-sizes', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('depop-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
