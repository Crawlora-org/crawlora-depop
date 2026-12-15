import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class DepopClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-depop-js/0.1.0" });
    this["brands"] = (...args) => this.request("depop-brands", ...args);
    this["categories"] = (...args) => this.request("depop-categories", ...args);
    this["item"] = (...args) => this.request("depop-item", ...args);
    this["itemSimilar"] = (...args) => this.request("depop-item-similar", ...args);
    this["search"] = (...args) => this.request("depop-search", ...args);
    this["searchSellers"] = (...args) => this.request("depop-search-sellers", ...args);
    this["searchFacets"] = (...args) => this.request("depop-search-facets", ...args);
    this["shop"] = (...args) => this.request("depop-shop", ...args);
    this["sizes"] = (...args) => this.request("depop-sizes", ...args);
    this["suggest"] = (...args) => this.request("depop-suggest", ...args);
  }
}

export { DepopClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default DepopClient;
