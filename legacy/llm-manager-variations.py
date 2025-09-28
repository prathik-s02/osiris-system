# # import os
# # import logging
# # from dotenv import load_dotenv, find_dotenv
# # import google.generativeai as genai
# # from llama_index.llms.gemini import Gemini

# # # ─── Logging Configuration ───────────────────────────────────────────────────
# # logging.basicConfig(
# #     level=logging.INFO,
# #     format="%(asctime)s - %(levelname)s - %(message)s",
# #     handlers=[logging.StreamHandler(), logging.FileHandler("llm_manager.log")],
# # )

# # # ─── Configuration ─────────────────────────────────────────────────────────────
# # load_dotenv(find_dotenv())

# # GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# # if not GOOGLE_API_KEY:
# #     raise EnvironmentError("GOOGLE_API_KEY environment variable is required but not set.")

# # genai.configure(api_key=GOOGLE_API_KEY)

# # # ─── Model Details & Fixed Configuration ──────────────────────────────────────
# # FIXED_MODEL = "models/gemini-2.5-flash"  # Correct format with models/ prefix
# # MAX_OUTPUT_TOKENS = 8192
# # TEMPERATURE = 0.7  # Higher temperature for more creative philosophical responses


# # class LLMManager(Gemini):
# #     """
# #     LLMManager wraps Gemini model for philosophical debate system
# #     with enhanced logging and error handling.
# #     """

# #     def __init__(self):
# #         super().__init__(
# #             model=FIXED_MODEL,
# #             api_key=GOOGLE_API_KEY,
# #             max_tokens=MAX_OUTPUT_TOKENS,
# #             temperature=TEMPERATURE,
# #         )
# #         logging.info(f"LLMManager initialized with model: {FIXED_MODEL}")

# #     def get_current_model(self) -> str:
# #         """
# #         Return the fixed model name.
# #         """
# #         return FIXED_MODEL

# #     def _call(self, prompt: str, **kwargs) -> str:
# #         """
# #         Delegate to complete().
# #         """
# #         return self.complete(prompt, **kwargs)

# #     def _identifying_params(self) -> dict:
# #         """
# #         Return identifying parameters.
# #         """
# #         return {
# #             "current_model": FIXED_MODEL,
# #             "max_output_tokens": MAX_OUTPUT_TOKENS,
# #             "temperature": TEMPERATURE,
# #         }

# #     def complete(self, prompt: str, **kwargs) -> str:
# #         """
# #         Wrap the base Gemini.complete() call with enhanced logging.
# #         """
# #         current_model = FIXED_MODEL

# #         try:
# #             logging.debug(f"Completing prompt with model: {current_model}")
# #             response = super().complete(prompt, **kwargs)

# #             # Enhanced logging for philosophical debate context
# #             prompt_length = len(prompt) if prompt else 0
# #             response_text = getattr(response, "text", None) or str(response)
# #             response_length = len(response_text)
            
# #             logging.info(
# #                 f"LLM Response: model={current_model} | "
# #                 f"prompt_length={prompt_length} | "
# #                 f"response_length={response_length}"
# #             )

# #             return response

# #         except Exception as e:
# #             msg = str(e)
# #             logging.error(f"Completion failed with model {current_model}: {msg}")
# #             raise e

# #     def generate_debate_response(self, philosopher: str, prompt: str, **kwargs) -> str:
# #         """
# #         Generate a response specifically for philosophical debate context.
# #         Adds philosopher-specific logging.
# #         """
# #         try:
# #             logging.info(f"Generating response for philosopher: {philosopher}")
# #             response = self.complete(prompt, **kwargs)
            
# #             response_text = getattr(response, "text", None) or str(response)
# #             logging.info(f"Generated {len(response_text)} character response for {philosopher}")
            
# #             return response_text
# #         except Exception as e:
# #             logging.error(f"Error generating response for {philosopher}: {e}")
# #             raise


# # # Singleton factory
# # _llm_manager: LLMManager = None


# # def init_llm_manager() -> LLMManager:
# #     """
# #     Initialize or return the existing singleton LLMManager.
# #     """
# #     global _llm_manager
# #     if _llm_manager is None:
# #         logging.info("Initializing new LLMManager singleton...")
# #         _llm_manager = LLMManager()
# #         logging.info(
# #             f"LLMManager singleton created with model: {_llm_manager.get_current_model()}"
# #         )
# #     else:
# #         logging.debug(
# #             f"Returning existing LLLManager singleton (model: {_llm_manager.get_current_model()})"
# #         )
# #     return _llm_manager


# # def get_llm_manager() -> LLMManager:
# #     """
# #     Return the singleton LLMManager.
# #     """
# #     return init_llm_manager()


# import os
# import logging
# from dotenv import load_dotenv, find_dotenv
# import google.generativeai as genai
# from llama_index.llms.gemini import Gemini

# # ─── Logging Configuration ───────────────────────────────────────────────────
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s",
#     handlers=[logging.StreamHandler(), logging.FileHandler("llm_manager.log")],
# )

# # ─── Configuration ─────────────────────────────────────────────────────────────
# load_dotenv(find_dotenv())

# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# if not GOOGLE_API_KEY:
#     raise EnvironmentError("GOOGLE_API_KEY environment variable is required but not set.")

# genai.configure(api_key=GOOGLE_API_KEY)

# # ─── Model Details & Fixed Configuration ──────────────────────────────────────
# FIXED_MODEL = "models/gemini-2.5-flash"  # Correct format with models/ prefix
# MAX_OUTPUT_TOKENS = 8192
# TEMPERATURE = 0.7  # Higher temperature for more creative philosophical responses


# class LLMManager(Gemini):
#     """
#     LLMManager wraps Gemini model for philosophical debate system
#     with enhanced logging and error handling.
#     """

#     def __init__(self):
#         super().__init__(
#             model=FIXED_MODEL,
#             api_key=GOOGLE_API_KEY,
#             max_tokens=MAX_OUTPUT_TOKENS,
#             temperature=TEMPERATURE,
#         )
#         logging.info(f"LLMManager initialized with model: {FIXED_MODEL}")

#     def get_current_model(self) -> str:
#         """
#         Return the fixed model name.
#         """
#         return FIXED_MODEL

#     def _call(self, prompt: str, **kwargs) -> str:
#         """
#         Delegate to complete().
#         """
#         return self.complete(prompt, **kwargs)

#     def _identifying_params(self) -> dict:
#         """
#         Return identifying parameters.
#         """
#         return {
#             "current_model": FIXED_MODEL,
#             "max_output_tokens": MAX_OUTPUT_TOKENS,
#             "temperature": TEMPERATURE,
#         }

#     def complete(self, prompt: str, json_mode: bool = False, **kwargs) -> str:
#         """
#         Wrap the base Gemini.complete() call with enhanced logging and JSON mode support.
#         """
#         try:
#             logging.debug(f"Completing prompt with model: {self.model}, json_mode: {json_mode}")

#             gen_config = genai.types.GenerationConfig(
#                 candidate_count=1,
#                 max_output_tokens=self.max_tokens,
#                 temperature=self.temperature,
#             )

#             if json_mode:
#                 gen_config.response_mime_type = "application/json"

#             response = self._model.generate_content(
#                 prompt,
#                 generation_config=gen_config,
#                 stream=False,
#             )

#             response_text = response.text
#             prompt_length = len(prompt) if prompt else 0
#             response_length = len(response_text)
            
#             logging.info(
#                 f"LLM Response: model={self.model} | "
#                 f"prompt_length={prompt_length} | "
#                 f"response_length={response_length}"
#             )

#             return response_text

#         except Exception as e:
#             msg = str(e)
#             logging.error(f"Completion failed with model {self.model}: {msg}")
#             raise e

#     def generate_debate_response(self, philosopher: str, prompt: str, **kwargs) -> str:
#         """
#         Generate a response specifically for philosophical debate context.
#         Adds philosopher-specific logging.
#         """
#         try:
#             logging.info(f"Generating response for philosopher: {philosopher}")
#             response = self.complete(prompt, **kwargs)
            
#             response_text = response
#             logging.info(f"Generated {len(response_text)} character response for {philosopher}")
            
#             return response_text
#         except Exception as e:
#             logging.error(f"Error generating response for {philosopher}: {e}")
#             raise


# # Singleton factory
# _llm_manager: LLMManager = None


# def init_llm_manager() -> LLMManager:
#     """
#     Initialize or return the existing singleton LLMManager.
#     """
#     global _llm_manager
#     if _llm_manager is None:
#         logging.info("Initializing new LLMManager singleton...")
#         _llm_manager = LLMManager()
#         logging.info(
#             f"LLMManager singleton created with model: {_llm_manager.get_current_model()}"
#         )
#     else:
#         logging.debug(
#             f"Returning existing LLLManager singleton (model: {_llm_manager.get_current_model()})"
#         )
#     return _llm_manager


# def get_llm_manager() -> LLMManager:
#     """
#     Return the singleton LLMManager.
#     """
#     return init_llm_manager()
