import { YahooFinanceClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new YahooFinanceClient({ apiKey });

  const calendars = await client.calendars({  });
  console.log("calendars", calendars);
  const industries = await client.industries({  });
  console.log("industries", industries);
