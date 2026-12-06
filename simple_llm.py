"""Step 3: Ask an IBM watsonx LLM a question."""
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_ibm import WatsonxLLM

import settings

settings.check_watsonx()

params = {
    GenParams.MAX_NEW_TOKENS: 700,  # longest answer the model may write
    GenParams.TEMPERATURE: 0.1,     # low = focused and predictable
}

llama_model = WatsonxLLM(
    model_id=settings.WATSONX_MODEL_ID,
    url=settings.WATSONX_URL,
    apikey=settings.WATSONX_APIKEY,
    project_id=settings.WATSONX_PROJECT_ID,
    params=params,
)

print(llama_model.invoke("How to read a book effectively?"))
