import ollama

# 간단한 프롬프트 실행
response = ollama.chat(
    model="gemma3:1b",
    options={"temperature":1, "top_p":0.2},
    messages=[
        {
            "role": "system",
            "content": "당신은 친절한 한국어 비서입니다.",
        },
        {
            "role": "user",
            "content": "파이썬에서 리스트를 정렬하는 방법을 설명해 주세요",
        },
    ],
)

print(response["message"]["content"])
