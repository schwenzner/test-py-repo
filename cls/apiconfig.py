class APIConfig:
  def __init__(self, api_key, model="gpt-3.5-turbo", max_tokens=100):
    self.api_key = api_key
    self.model = model
    self.max_tokens = max_tokens
    self.base_url = "https://api.openai.com/v1"