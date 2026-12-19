# Rust

`opencode-ai` is the Rust port of `@opencode/ai`, with the same providers. Its calls are async, so run them in a runtime such as Tokio. It needs Rust 1.88 or later.

{% code title="Terminal" %}
```sh
cargo add opencode-ai
```
{% endcode %}

## Generate text <a href="#generate-text" id="generate-text"></a>

`OpenAi::from_env()` reads `OPENAI_API_KEY`. Create a `Client` and pass a request to `client.text`:

```rust
use opencode_ai::providers::openai::OpenAi;
use opencode_ai::{Client, Request, Result};

let client = Client::default_http();
let model = OpenAi::from_env().model("gpt-4.1-mini");
let answer = client
    .text(Request::prompt(
        model,
        "Name the largest planet in one word.",
    ))
    .await?;
println!("{answer}");
```

## Stream text <a href="#stream-text" id="stream-text"></a>

`client.stream` returns the response as events. Text arrives in `StreamEvent::TextDelta` events:

```rust
use opencode_ai::providers::openai::OpenAi;
use opencode_ai::{Client, Request, Result, StreamEvent};

let client = Client::default_http();
let model = OpenAi::from_env().model("gpt-4.1-mini");
let mut stream = client
    .stream(Request::prompt(model, "Count from 1 to 5."))
    .await?;

while let Some(event) = stream.next().await {
    if let StreamEvent::TextDelta(delta) = event? {
        print!("{}", delta.text);
    }
}
```

See [docs.rs](https://docs.rs/opencode-ai) for tools, media, and the full API.
