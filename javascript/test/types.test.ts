import { DepopClient } from "../src/index.js";

const client = new DepopClient({ apiKey: "test-key" });
void client.item({"slug": "sample"});
void client.request("depop-item", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("depop-item", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("depop-item", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.item({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("depop-item", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("depop-item", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.brands();
void client.request("depop-brands");
// @ts-expect-error The selected operation requires its documented params.
void client.item();
