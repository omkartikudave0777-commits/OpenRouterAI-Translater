import os
from langchain.prompts import PromptTemplate
from implementation import openrouter_client as ai_client


def run_prompt(language,message):
    demo_template = '''You are a professional translator. 
                        Translate the following text into {TARGET_LANGUAGE}. 
                        Keep the meaning, tone, and style the same. 
                        Do not add or remove any content.

                        Text:
                        "{INPUT_TEXT}"'''

    demo_prompt = PromptTemplate(
            input_variables=['TARGET_LANGUAGE','INPUT_TEXT'],
            template=demo_template
    )
    result = demo_prompt.format(TARGET_LANGUAGE=language,INPUT_TEXT=message)

    chain1 = ai_client.openrouter_ai(result)

    return chain1


