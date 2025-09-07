# GenAI Text API

This is a small GenAI REST API that takes text and either:
- **Summarizes** it in 3-4 sentences, or  
- **Translates** it into another language depending on the endpoint used.

**Workflow:**  
`API Gateway -> Lambda -> Bedrock`

---

## Endpoints
- `POST /summarize` -> Summarize text
- `POST /translate` -> Translate text (requires `"lang"` in body)

### Example Request (Summarize)
```json
{
    "text": "Alice trained for months to run her first marathon. Her family cheered her on at the finish line, and she proved to herself that persistence pays off."
}
```

### Example Response (Summarize)
```json
{
    "resource": "/summarize",
    "original_text": "Alice trained for months to run her first marathon. Her family cheered her on at the finish line, and she proved to herself that persistence pays off.",
    "result": "Alice trained hard for her first marathon, and her family cheered her on at the finish line. She proved that persistence pays off and achieved her goal."
}
```

### Example Request (Translate)
```json
{
    "lang": "Japanese",
    "text": "Alice trained for months to run her first marathon. Her family cheered her on at the finish line, and she proved to herself that persistence pays off."
}
```

### Example Response (Translate)
```json
{
    "resource": "/translate",
    "original_text": "Alice trained for months to run her first marathon. Her family cheered her on at the finish line, and she proved to herself that persistence pays off.",
    "result": "アリスは1年間トレーニングを行い、初めてマラソンに挑戦しました。ゴールで家族が応援し、粘り強さの重要性を身をもって体験しました。"
}
```
---
### Example

![example gif in action](sample.gif)