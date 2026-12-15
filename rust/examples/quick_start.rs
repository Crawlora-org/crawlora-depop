use crawlora_depop::{Client, DepopSearchParams, ModelDepopSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .depop
        .search(DepopSearchParams {
            query: Some("denim jacket".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelDepopSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
