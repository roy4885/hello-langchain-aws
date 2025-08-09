from langchain_aws import ChatBedrock

llm = ChatBedrock(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0"
)

response = llm.invoke("안녕! 나는 langchain을 이용해.")
print(response.content)

'''output

안녕하세요! LangChain에 대해 관심이 있으시군요. LangChain은 대규모 언어 모델(LLM)을 사용하여 애플리케이션을 구축하는 데 도움을 주는 강력한 프레임워크입니다. 어떤 부분에 대해 더 자세히 알고 싶으신가요? 예를 들어:

1. LangChain의 기본 개념
2. LangChain을 사용한 프로젝트 시작하기
3. LangChain의 주요 기능
4. LangChain과 다른 AI 도구의 통합
5. LangChain을 사용한 특정 응용 프로그램 개발

어떤 주제에 대해 더 자세히 알고 싶으신지 말씀해 주시면, 그에 맞는 정보를 제공해 드리겠습니다.
'''
