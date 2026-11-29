from app.main import app


def test_openapi_has_examples_tags_and_error_contracts() -> None:
    schema = app.openapi()
    assert schema["info"]["description"].startswith("AI-powered")
    assert "reviews" in {tag["name"] for tag in schema["tags"]}
    review_post = schema["paths"]["/api/v1/reviews"]["post"]
    request_schema = review_post["requestBody"]["content"]["application/json"]["schema"]
    assert "example" in schema["components"]["schemas"][request_schema["$ref"].split("/")[-1]]
    assert "422" in review_post["responses"]
    assert "404" in schema["paths"]["/api/v1/reviews/{task_id}"]["get"]["responses"]
