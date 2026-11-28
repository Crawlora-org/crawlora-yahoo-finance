import { YahooFinanceClient } from "../src/index.js";

const client = new YahooFinanceClient({ apiKey: "test-key" });
void client.calendar({"type": "earnings"});
void client.request("yahoo-finance-calendar", {"type": "earnings"});
const streamResponse: Promise<Response> = client.request("yahoo-finance-calendar", {"type": "earnings"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("yahoo-finance-calendar", {"type": "earnings"}, { responseType: "stream" });
const directStream: Promise<Response> = client.calendar({"type": "earnings"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("yahoo-finance-calendar", {"type": "earnings", "start": "sample", "end": "sample", "limit": 1, "offset": 1, "market_cap": 1, "filter_most_active": true}, { responseType: "text" });
const rawText: Promise<string> = client.request("yahoo-finance-calendar", {"type": "earnings"}, { responseType: "text" });
void rawText;


void client.calendars();
void client.request("yahoo-finance-calendars");
// @ts-expect-error The selected operation requires its documented params.
void client.calendar();
