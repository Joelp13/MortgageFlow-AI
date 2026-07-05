from app.utils.llm_response_parser import LLMResponseParser

print("=" * 50)
print("TEST 1: Markdown JSON")
print("=" * 50)

response = """```json
{
    "status": "ok",
    "confidence": 0.95
}
```"""

print(LLMResponseParser.parse_json_response(response))

print("\n" + "=" * 50)
print("TEST 2: Plain JSON")
print("=" * 50)

response = """
{
    "status": "success",
    "message": "Hello"
}
"""

print(LLMResponseParser.parse_json_response(response))

print("\n" + "=" * 50)
print("TEST 3: Invalid JSON")
print("=" * 50)

try:
    response = "This is not JSON"

    print(LLMResponseParser.parse_json_response(response))

except Exception as e:
    print("Caught Exception:")
    print(e)