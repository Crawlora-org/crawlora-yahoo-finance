use crawlora_yahoo_finance::{Client, YahooFinanceCalendarsParams, ModelYahoofinanceCalendarsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .yahoo_finance
        .calendars(Default::default())
        .await?;
    let data: ModelYahoofinanceCalendarsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
