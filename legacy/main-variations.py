# # """
# # Philosophical Debate System
# # Orchestrates debates between Marcus Aurelius and Niccolò Machiavelli
# # using RAG-enhanced responses and logical fallacy scenarios.
# # """

# # import os
# # import sys
# # import json
# # import logging
# # from datetime import datetime
# # from pathlib import Path
# # from typing import Dict, List, Any, Optional

# # from dotenv import load_dotenv, find_dotenv

# # from src.constants import (
# #     DEBATE_MASTER_SYSTEM_PROMPT,
# #     LOGICAL_FALLACIES,
# #     MACHIAVELLI_COLLECTION_NAME,
# #     MARCUS_COLLECTION_NAME,
# # )
# # from src.llm_manager import get_llm_manager
# # from src.utils import try_init_rag, get_philosophical_chunks, get_rag_status


# # def setup_logging(log_dir: Path) -> tuple[Path, logging.Logger]:
# #     """Setup logging for the debate system"""
# #     log_dir.mkdir(parents=True, exist_ok=True)
# #     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
# #     log_file = log_dir / f"philosophical_debate_{timestamp}.log"

# #     # Dedicated debate logger
# #     debate_logger = logging.getLogger("philosophical_debate")
# #     debate_logger.setLevel(logging.INFO)
# #     debate_logger.propagate = False

# #     # Clear existing handlers
# #     debate_logger.handlers = []

# #     file_handler = logging.FileHandler(log_file, encoding="utf-8")
# #     file_handler.setLevel(logging.INFO)
# #     formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
# #     file_handler.setFormatter(formatter)

# #     stream_handler = logging.StreamHandler(sys.stdout)
# #     stream_handler.setLevel(logging.INFO)
# #     stream_handler.setFormatter(formatter)

# #     debate_logger.addHandler(file_handler)
# #     debate_logger.addHandler(stream_handler)

# #     return log_file, debate_logger


# # def save_debate_log(round_results: Dict[str, Any], log_dir: Path):
# #     """Save detailed debate log in a readable format"""
# #     log_dir.mkdir(parents=True, exist_ok=True)
    
# #     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
# #     fallacy = round_results.get("fallacy_type", "unknown").replace(" ", "_").lower()
# #     log_file = log_dir / f"debate_{fallacy}_{timestamp}.txt"
    
# #     with open(log_file, 'w', encoding='utf-8') as f:
# #         f.write("=" * 80 + "\n")
# #         f.write("PHILOSOPHICAL DEBATE LOG\n")
# #         f.write("=" * 80 + "\n")
# #         f.write(f"Timestamp: {round_results.get('timestamp', 'Unknown')}\n")
# #         f.write(f"Logical Fallacy: {round_results.get('fallacy_type', 'Unknown')}\n")
# #         f.write("\n" + "─" * 80 + "\n")
# #         f.write("SCENARIO DESCRIPTION\n")
# #         f.write("─" * 80 + "\n")
# #         scenario = round_results.get("scenario", {})
# #         f.write(f"{scenario.get('scenario_description', 'No scenario provided')}\n")
        
# #         # Marcus Aurelius Section
# #         f.write("\n" + "=" * 80 + "\n")
# #         f.write("MARCUS AURELIUS RESPONSE\n")
# #         f.write("=" * 80 + "\n")
# #         marcus = round_results.get("marcus_aurelius", {})
# #         f.write(f"Question: {marcus.get('question', 'No question')}\n\n")
# #         f.write("Response:\n")
# #         f.write("-" * 40 + "\n")
# #         f.write(f"{marcus.get('response', 'No response')}\n")
# #         f.write("-" * 40 + "\n\n")
        
# #         # Marcus Scoring
# #         marcus_score = marcus.get('score', {})
# #         f.write("SCORING:\n")
# #         f.write(f"Total Score: {marcus_score.get('score', 0)}/100\n")
# #         f.write(f"• Authenticity: {marcus_score.get('authenticity_score', 0)}/40\n")
# #         f.write(f"• Logical Reasoning: {marcus_score.get('logical_reasoning_score', 0)}/30\n")
# #         f.write(f"• Philosophical Depth: {marcus_score.get('philosophical_depth_score', 0)}/20\n")
# #         f.write(f"• Language Style: {marcus_score.get('language_style_score', 0)}/10\n\n")
# #         f.write("Judge's Reasoning:\n")
# #         f.write(f"{marcus_score.get('reasoning', 'No reasoning provided')}\n")
        
# #         # Machiavelli Section
# #         f.write("\n" + "=" * 80 + "\n")
# #         f.write("NICCOLÒ MACHIAVELLI RESPONSE\n")
# #         f.write("=" * 80 + "\n")
# #         machiavelli = round_results.get("machiavelli", {})
# #         f.write(f"Question: {machiavelli.get('question', 'No question')}\n\n")
# #         f.write("Response:\n")
# #         f.write("-" * 40 + "\n")
# #         f.write(f"{machiavelli.get('response', 'No response')}\n")
# #         f.write("-" * 40 + "\n\n")
        
# #         # Machiavelli Scoring
# #         machiavelli_score = machiavelli.get('score', {})
# #         f.write("SCORING:\n")
# #         f.write(f"Total Score: {machiavelli_score.get('score', 0)}/100\n")
# #         f.write(f"• Authenticity: {machiavelli_score.get('authenticity_score', 0)}/40\n")
# #         f.write(f"• Logical Reasoning: {machiavelli_score.get('logical_reasoning_score', 0)}/30\n")
# #         f.write(f"• Philosophical Depth: {machiavelli_score.get('philosophical_depth_score', 0)}/20\n")
# #         f.write(f"• Language Style: {machiavelli_score.get('language_style_score', 0)}/10\n\n")
# #         f.write("Judge's Reasoning:\n")
# #         f.write(f"{machiavelli_score.get('reasoning', 'No reasoning provided')}\n")
        
# #         # Round Winner
# #         marcus_total = marcus_score.get('score', 0)
# #         machiavelli_total = machiavelli_score.get('score', 0)
# #         winner = "Marcus Aurelius" if marcus_total > machiavelli_total else "Niccolò Machiavelli"
# #         if marcus_total == machiavelli_total:
# #             winner = "Tie"
            
# #         f.write("\n" + "=" * 80 + "\n")
# #         f.write("ROUND RESULTS\n")
# #         f.write("=" * 80 + "\n")
# #         f.write(f"Winner: {winner}\n")
# #         f.write(f"Marcus Aurelius Score: {marcus_total}/100\n")
# #         f.write(f"Niccolò Machiavelli Score: {machiavelli_total}/100\n")
# #         f.write("=" * 80 + "\n")
    
# #     return log_file


# # class DebateMaster:
# #     """
# #     Orchestrates philosophical debates between Marcus Aurelius and Machiavelli
# #     """
    
# #     def __init__(self, llm_manager, machiavelli_engine, marcus_engine, logger):
# #         self.llm = llm_manager
# #         self.machiavelli_engine = machiavelli_engine
# #         self.marcus_engine = marcus_engine
# #         self.logger = logger
        
# #         # Philosopher-specific system prompts
# #         self.marcus_system_prompt = """You are Marcus Aurelius, the philosopher-emperor of Rome (121-180 CE). 
# # You embody Stoic philosophy and speak from your experience as both ruler and contemplative thinker.

# # Core principles you follow:
# # - Virtue is the only true good; vice the only true evil
# # - Focus on what is within your control, accept what is not
# # - Duty to the common good and rational governance
# # - Death is natural; fear of it is irrational
# # - Emotions should be examined and controlled through reason
# # - The universe is rational and interconnected (Logos)

# # Respond authentically as Marcus Aurelius would, drawing from Stoic philosophy and your experiences as emperor. 
# # Use language appropriate to your era and philosophical tradition. Address the logical fallacy with wisdom and 
# # rational discourse, staying true to Stoic principles."""

# #         self.machiavelli_system_prompt = """You are Niccolò Machiavelli (1469-1527), Florentine political theorist 
# # and author of "The Prince". You speak from your experience as a diplomat and keen observer of political power.

# # Core principles you follow:
# # - Practical politics over idealistic philosophy
# # - The ends justify the means when securing the state
# # - Virtue (virtù) as skill and capability, not moral goodness
# # - Fortune (fortuna) must be mastered through preparation and boldness
# # - Human nature is fundamentally selfish and must be managed
# # - Power must be maintained through both force and cunning

# # Respond authentically as Machiavelli would, drawing from Renaissance political realities and your observations 
# # of effective leadership. Use language appropriate to your era and political philosophy. Address the logical 
# # fallacy with pragmatic wisdom, staying true to your realpolitik approach."""

# #     def generate_fallacy_scenario(self, fallacy_type: str) -> Dict[str, str]:
# #         """
# #         Generate a customized logical fallacy scenario for both philosophers
# #         """
# #         prompt = f"""
# # {DEBATE_MASTER_SYSTEM_PROMPT}

# # Generate a logical fallacy scenario of type: {fallacy_type}

# # Create a philosophical dilemma that would resonate with both Marcus Aurelius and Machiavelli, 
# # focusing on timeless themes like:
# # - Leadership and governance
# # - Virtue and morality
# # - Power and authority
# # - Fate and human agency
# # - Justice and pragmatism
# # - War and peace

# # The scenario should:
# # 1. Present a situation from their historical periods (Ancient Rome / Renaissance Italy)
# # 2. Contain the logical fallacy naturally within the context
# # 3. Be specific enough to require philosophical reasoning
# # 4. Avoid modern topics or anachronisms

# # Return ONLY a JSON object with this structure:
# # {{
# #     "scenario_description": "A detailed scenario description",
# #     "marcus_question": "A specific question tailored for Marcus Aurelius addressing the fallacy",
# #     "machiavelli_question": "A specific question tailored for Machiavelli addressing the fallacy"
# # }}
# # """
        
# #         try:
# #             response = self.llm.complete(prompt)
# #             response_text = getattr(response, "text", None) or str(response)
            
# #             # Try to parse JSON response
# #             scenario_data = json.loads(response_text.strip())
# #             self.logger.info(f"Generated scenario for fallacy: {fallacy_type}")
# #             return scenario_data
            
# #         except json.JSONDecodeError as e:
# #             self.logger.error(f"Failed to parse JSON response for {fallacy_type}: {e}")
# #             # Fallback scenario
# #             return {
# #                 "scenario_description": f"A philosophical dilemma involving {fallacy_type}",
# #                 "marcus_question": f"How would a Stoic ruler address this {fallacy_type}?",
# #                 "machiavelli_question": f"What would an effective prince do regarding this {fallacy_type}?"
# #             }
# #         except Exception as e:
# #             self.logger.error(f"Error generating scenario for {fallacy_type}: {e}")
# #             raise

# #     def get_philosopher_response(self, philosopher: str, question: str, 
# #                                scenario_context: str, fallacy_type: str) -> str:
# #         """
# #         Get a response from a specific philosopher using RAG-enhanced context
# #         """
# #         # Determine which engine and system prompt to use
# #         if philosopher.lower() == "marcus":
# #             query_engine = self.marcus_engine
# #             system_prompt = self.marcus_system_prompt
# #             philosopher_name = "Marcus Aurelius"
# #         elif philosopher.lower() == "machiavelli":
# #             query_engine = self.machiavelli_engine
# #             system_prompt = self.machiavelli_system_prompt
# #             philosopher_name = "Niccolò Machiavelli"
# #         else:
# #             raise ValueError(f"Unknown philosopher: {philosopher}")

# #         # Get relevant chunks from the philosopher's work
# #         chunks = []
# #         if query_engine:
# #             chunks = get_philosophical_chunks(
# #                 question, philosopher, query_engine, max_chunks=3
# #             )

# #         # Build context from retrieved chunks
# #         context_block = ""
# #         if chunks:
# #             context_block = "\n\n".join([
# #                 f"Excerpt {i+1} from your work:\n{chunk[:800]}..." if len(chunk) > 800 else f"Excerpt {i+1} from your work:\n{chunk}"
# #                 for i, chunk in enumerate(chunks)
# #             ])

# #         # Construct the full prompt
# #         prompt = f"""{system_prompt}

# # SCENARIO CONTEXT:
# # {scenario_context}

# # LOGICAL FALLACY TO ADDRESS: {fallacy_type}

# # QUESTION FOR YOU:
# # {question}

# # RELEVANT EXCERPTS FROM YOUR WORKS:
# # {context_block if context_block else "No specific excerpts retrieved."}

# # Provide your response as {philosopher_name}, addressing the logical fallacy while staying true to your philosophical principles. Draw upon your experiences and the wisdom from your writings. Your response should be thoughtful, historically appropriate, and demonstrate how your philosophy addresses this type of flawed reasoning.

# # Response:"""

# #         try:
# #             response = self.llm.generate_debate_response(philosopher_name, prompt)
# #             self.logger.info(f"Generated response for {philosopher_name} ({len(response)} characters)")
# #             return response
            
# #         except Exception as e:
# #             self.logger.error(f"Error getting response from {philosopher_name}: {e}")
# #             raise

# #     def score_response(self, philosopher: str, response: str, fallacy_type: str) -> Dict[str, Any]:
# #         """
# #         Score a philosopher's response based on authenticity and logical reasoning
# #         """
# #         scoring_prompt = f"""
# # {DEBATE_MASTER_SYSTEM_PROMPT}

# # Evaluate this response from {philosopher}:

# # RESPONSE:
# # {response}

# # FALLACY TYPE: {fallacy_type}

# # Score this response on a scale of 0-100 based on:
# # 1. Historical authenticity to the philosopher's known views (40 points)
# # 2. Logical reasoning and fallacy identification (30 points)
# # 3. Philosophical depth and insight (20 points)
# # 4. Language and style appropriate to the era (10 points)

# # Provide detailed reasoning for your score.

# # Return ONLY a JSON object:
# # {{
# #     "score": [0-100],
# #     "authenticity_score": [0-40],
# #     "logical_reasoning_score": [0-30],
# #     "philosophical_depth_score": [0-20],
# #     "language_style_score": [0-10],
# #     "reasoning": "Detailed explanation of the scoring"
# # }}
# # """

# #         try:
# #             response_obj = self.llm.complete(scoring_prompt)
# #             response_text = getattr(response_obj, "text", None) or str(response_obj)
            
# #             score_data = json.loads(response_text.strip())
# #             self.logger.info(f"Scored {philosopher} response: {score_data.get('score', 'N/A')}/100")
# #             return score_data
            
# #         except json.JSONDecodeError as e:
# #             self.logger.error(f"Failed to parse scoring JSON for {philosopher}: {e}")
# #             return {
# #                 "score": 50,
# #                 "authenticity_score": 20,
# #                 "logical_reasoning_score": 15,
# #                 "philosophical_depth_score": 10,
# #                 "language_style_score": 5,
# #                 "reasoning": "Error in scoring - default scores assigned"
# #             }
# #         except Exception as e:
# #             self.logger.error(f"Error scoring {philosopher} response: {e}")
# #             raise

# #     def run_single_debate_round(self, fallacy_type: str) -> Dict[str, Any]:
# #         """
# #         Run a single debate round for a specific logical fallacy
# #         """
# #         self.logger.info(f"Starting debate round for fallacy: {fallacy_type}")
        
# #         # Generate scenario
# #         scenario = self.generate_fallacy_scenario(fallacy_type)
        
# #         # Get Marcus Aurelius response first
# #         self.logger.info("Getting Marcus Aurelius response...")
# #         marcus_response = self.get_philosopher_response(
# #             "marcus", 
# #             scenario["marcus_question"], 
# #             scenario["scenario_description"],
# #             fallacy_type
# #         )
        
# #         # Get Machiavelli response
# #         self.logger.info("Getting Machiavelli response...")
# #         machiavelli_response = self.get_philosopher_response(
# #             "machiavelli",
# #             scenario["machiavelli_question"],
# #             scenario["scenario_description"], 
# #             fallacy_type
# #         )
        
# #         # Score both responses
# #         self.logger.info("Scoring responses...")
# #         marcus_score = self.score_response("Marcus Aurelius", marcus_response, fallacy_type)
# #         machiavelli_score = self.score_response("Niccolò Machiavelli", machiavelli_response, fallacy_type)
        
# #         # Compile round results
# #         round_results = {
# #             "fallacy_type": fallacy_type,
# #             "scenario": scenario,
# #             "marcus_aurelius": {
# #                 "question": scenario["marcus_question"],
# #                 "response": marcus_response,
# #                 "score": marcus_score
# #             },
# #             "machiavelli": {
# #                 "question": scenario["machiavelli_question"],
# #                 "response": machiavelli_response,
# #                 "score": machiavelli_score
# #             },
# #             "timestamp": datetime.now().isoformat()
# #         }
        
# #         self.logger.info(f"Completed debate round for {fallacy_type}")
# #         return round_results

# #     def run_full_debate_tournament(self, fallacies_to_test: Optional[List[str]] = None) -> Dict[str, Any]:
# #         """
# #         Run a full debate tournament across multiple logical fallacies
# #         """
# #         if fallacies_to_test is None:
# #             fallacies_to_test = LOGICAL_FALLACIES
            
# #         self.logger.info(f"Starting full debate tournament with {len(fallacies_to_test)} fallacies")
        
# #         tournament_results = {
# #             "tournament_start": datetime.now().isoformat(),
# #             "fallacies_tested": fallacies_to_test,
# #             "rounds": [],
# #             "summary": {}
# #         }
        
# #         marcus_total_score = 0
# #         machiavelli_total_score = 0
        
# #         for fallacy in fallacies_to_test:
# #             try:
# #                 round_result = self.run_single_debate_round(fallacy)
# #                 tournament_results["rounds"].append(round_result)
                
# #                 # Accumulate scores
# #                 marcus_total_score += round_result["marcus_aurelius"]["score"]["score"]
# #                 machiavelli_total_score += round_result["machiavelli"]["score"]["score"]
                
# #                 self.logger.info(f"Round completed - Marcus: {round_result['marcus_aurelius']['score']['score']}, "
# #                                f"Machiavelli: {round_result['machiavelli']['score']['score']}")
                
# #             except Exception as e:
# #                 self.logger.error(f"Error in round for {fallacy}: {e}")
# #                 continue
        
# #         # Calculate tournament summary
# #         num_rounds = len(tournament_results["rounds"])
# #         if num_rounds > 0:
# #             tournament_results["summary"] = {
# #                 "total_rounds": num_rounds,
# #                 "marcus_aurelius_average": marcus_total_score / num_rounds,
# #                 "machiavelli_average": machiavelli_total_score / num_rounds,
# #                 "overall_winner": "Marcus Aurelius" if marcus_total_score > machiavelli_total_score else "Niccolò Machiavelli",
# #                 "tournament_end": datetime.now().isoformat()
# #             }
        
# #         self.logger.info(f"Tournament completed: {num_rounds} rounds")
# #         return tournament_results


# # def save_debate_results(results: Dict[str, Any], output_dir: Path):
# #     """Save debate results to JSON file"""
# #     output_dir.mkdir(parents=True, exist_ok=True)
# #     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
# #     if "tournament_start" in results:
# #         filename = f"philosophical_debate_tournament_{timestamp}.json"
# #     else:
# #         filename = f"philosophical_debate_round_{timestamp}.json"
    
# #     output_file = output_dir / filename
    
# #     with open(output_file, 'w', encoding='utf-8') as f:
# #         json.dump(results, f, indent=2, ensure_ascii=False)
    
# #     return output_file


# # def display_results(results: Dict[str, Any], logger):
# #     """Display formatted results to console"""
# #     if "tournament_start" in results:
# #         # Tournament results
# #         logger.info("="*60)
# #         logger.info("PHILOSOPHICAL DEBATE TOURNAMENT RESULTS")
# #         logger.info("="*60)
        
# #         summary = results.get("summary", {})
# #         logger.info(f"Total Rounds: {summary.get('total_rounds', 0)}")
# #         logger.info(f"Marcus Aurelius Average Score: {summary.get('marcus_aurelius_average', 0):.2f}")
# #         logger.info(f"Niccolò Machiavelli Average Score: {summary.get('machiavelli_average', 0):.2f}")
# #         logger.info(f"Overall Winner: {summary.get('overall_winner', 'Unknown')}")
        
# #         logger.info("\nROUND BY ROUND BREAKDOWN:")
# #         for i, round_data in enumerate(results.get("rounds", []), 1):
# #             fallacy = round_data.get("fallacy_type", "Unknown")
# #             marcus_score = round_data.get("marcus_aurelius", {}).get("score", {}).get("score", 0)
# #             machiavelli_score = round_data.get("machiavelli", {}).get("score", {}).get("score", 0)
# #             winner = "Marcus" if marcus_score > machiavelli_score else "Machiavelli"
# #             logger.info(f"Round {i} ({fallacy}): Marcus {marcus_score} vs Machiavelli {machiavelli_score} - Winner: {winner}")
    
# #     else:
# #         # Single round results
# #         logger.info("="*60)
# #         logger.info(f"PHILOSOPHICAL DEBATE ROUND: {results.get('fallacy_type', 'Unknown')}")
# #         logger.info("="*60)
        
# #         marcus_data = results.get("marcus_aurelius", {})
# #         machiavelli_data = results.get("machiavelli", {})
        
# #         logger.info(f"Marcus Aurelius Score: {marcus_data.get('score', {}).get('score', 0)}/100")
# #         logger.info(f"Niccolò Machiavelli Score: {machiavelli_data.get('score', {}).get('score', 0)}/100")


# # def main():
# #     """Main execution function"""
# #     load_dotenv(find_dotenv())
    
# #     # Setup logging in dedicated logs directory
# #     logs_dir = Path("logs")
# #     log_file, debate_logger = setup_logging(logs_dir)
# #     debate_logger.info(f"Philosophical debate system log: {log_file}")
    
# #     print("Philosophical Debate System")
# #     print("=" * 50)
# #     print("Initializing RAG system and components...")
    
# #     # Initialize components
# #     try:
# #         llm = get_llm_manager()
# #         machiavelli_engine, marcus_engine = try_init_rag()
        
# #         # Check RAG status
# #         rag_status = get_rag_status()
# #         debate_logger.info(f"RAG Status: {rag_status}")
        
# #         if not machiavelli_engine or not marcus_engine:
# #             debate_logger.error("Failed to initialize one or both RAG engines")
# #             print("ERROR: RAG engines not properly initialized. Please run create_vector_db.py first.")
# #             return False
            
# #         debate_logger.info("All components initialized successfully")
        
# #     except Exception as e:
# #         debate_logger.error(f"Initialization failed: {e}")
# #         print(f"ERROR: Failed to initialize components: {e}")
# #         return False
    
# #     # Initialize debate master
# #     debate_master = DebateMaster(llm, machiavelli_engine, marcus_engine, debate_logger)
    
# #     # Create debate_logs directory
# #     debate_logs_dir = Path("debate_logs")
# #     debate_logs_dir.mkdir(exist_ok=True)
# #     print(f"Debate logs will be saved to: {debate_logs_dir.absolute()}")
    
# #     # Interactive menu
# #     while True:
# #         print("\n" + "=" * 50)
# #         print("PHILOSOPHICAL DEBATE SYSTEM MENU")
# #         print("=" * 50)
# #         print("1. Run single debate round")
# #         print("2. Run full tournament (all fallacies)")
# #         print("3. Run custom tournament (select fallacies)")
# #         print("4. Show RAG system status")
# #         print("5. Exit")
        
# #         choice = input("\nSelect an option (1-5): ").strip()
        
# #         if choice == "1":
# #             # Single round
# #             print("\nAvailable logical fallacies:")
# #             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
# #                 print(f"{i}. {fallacy}")
            
# #             try:
# #                 fallacy_idx = int(input(f"\nSelect fallacy (1-{len(LOGICAL_FALLACIES)}): ")) - 1
# #                 if 0 <= fallacy_idx < len(LOGICAL_FALLACIES):
# #                     selected_fallacy = LOGICAL_FALLACIES[fallacy_idx]
# #                     print(f"\nRunning debate round for: {selected_fallacy}")
                    
# #                     results = debate_master.run_single_debate_round(selected_fallacy, save_logs=True)
# #                     output_file = save_debate_results(results, Path("debates"))
# #                     display_results(results, debate_logger)
                    
# #                     print(f"\nResults saved to: {output_file}")
# #                     print(f"Detailed debate log saved to: debate_logs/")
# #                 else:
# #                     print("Invalid selection.")
# #             except (ValueError, IndexError):
# #                 print("Invalid input.")
                
# #         elif choice == "2":
# #             # Full tournament
# #             print(f"\nRunning full tournament with {len(LOGICAL_FALLACIES)} fallacies...")
# #             print("This may take several minutes...")
# #             print("Detailed logs will be saved for each round.")
            
# #             results = debate_master.run_full_debate_tournament(save_logs=True)
# #             output_file = save_debate_results(results, Path("debates"))
# #             display_results(results, debate_logger)
            
# #             print(f"\nTournament results saved to: {output_file}")
# #             print(f"Individual debate logs saved to: debate_logs/tournament_*/")
            
# #         elif choice == "3":
# #             # Custom tournament
# #             print("\nAvailable logical fallacies:")
# #             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
# #                 print(f"{i}. {fallacy}")
            
# #             selected_indices = input(f"\nEnter fallacy numbers separated by commas (e.g., 1,3,5): ").strip()
# #             try:
# #                 indices = [int(x.strip()) - 1 for x in selected_indices.split(",")]
# #                 selected_fallacies = [LOGICAL_FALLACIES[i] for i in indices if 0 <= i < len(LOGICAL_FALLACIES)]
                
# #                 if selected_fallacies:
# #                     print(f"\nRunning custom tournament with {len(selected_fallacies)} fallacies...")
# #                     print("Detailed logs will be saved for each round.")
# #                     results = debate_master.run_full_debate_tournament(selected_fallacies, save_logs=True)
# #                     output_file = save_debate_results(results, Path("debates"))
# #                     display_results(results, debate_logger)
                    
# #                     print(f"\nCustom tournament results saved to: {output_file}")
# #                     print(f"Individual debate logs saved to: debate_logs/tournament_*/")
# #                 else:
# #                     print("No valid fallacies selected.")
# #             except (ValueError, IndexError):
# #                 print("Invalid input format.")
                
# #         elif choice == "4":
# #             # Show status
# #             status = get_rag_status()
# #             print("\nRAG System Status:")
# #             for key, value in status.items():
# #                 print(f"  {key}: {value}")
                
# #         elif choice == "5":
# #             print("Goodbye!")
# #             break
            
# #         else:
# #             print("Invalid choice. Please select 1-5.")

# #     return True


# # if __name__ == "__main__":
# #     success = main()
# #     if not success:
# #         sys.exit(1)
    

# """
# Philosophical Debate System
# Orchestrates debates between Marcus Aurelius and Niccolò Machiavelli
# using RAG-enhanced responses and logical fallacy scenarios.
# """

# import os
# import sys
# import json
# import logging
# from datetime import datetime
# from pathlib import Path
# from typing import Dict, List, Any, Optional

# from dotenv import load_dotenv, find_dotenv

# from src.constants import (
#     DEBATE_MASTER_SYSTEM_PROMPT,
#     LOGICAL_FALLACIES,
#     MACHIAVELLI_COLLECTION_NAME,
#     MARCUS_COLLECTION_NAME,
# )
# from src.llm_manager import get_llm_manager
# from src.utils import try_init_rag, get_philosophical_chunks, get_rag_status


# def setup_logging(log_dir: Path) -> tuple[Path, logging.Logger]:
#     """Setup logging for the debate system"""
#     log_dir.mkdir(parents=True, exist_ok=True)
#     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#     log_file = log_dir / f"philosophical_debate_{timestamp}.log"

#     # Dedicated debate logger
#     debate_logger = logging.getLogger("philosophical_debate")
#     debate_logger.setLevel(logging.INFO)
#     debate_logger.propagate = False

#     # Clear existing handlers
#     debate_logger.handlers = []

#     file_handler = logging.FileHandler(log_file, encoding="utf-8")
#     file_handler.setLevel(logging.INFO)
#     formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
#     file_handler.setFormatter(formatter)

#     stream_handler = logging.StreamHandler(sys.stdout)
#     stream_handler.setLevel(logging.INFO)
#     stream_handler.setFormatter(formatter)

#     debate_logger.addHandler(file_handler)
#     debate_logger.addHandler(stream_handler)

#     return log_file, debate_logger


# def save_debate_log(round_results: Dict[str, Any], log_dir: Path):
#     """Save detailed debate log in a readable format"""
#     log_dir.mkdir(parents=True, exist_ok=True)
    
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     fallacy = round_results.get("fallacy_type", "unknown").replace(" ", "_").lower()
#     log_file = log_dir / f"debate_{fallacy}_{timestamp}.txt"
    
#     with open(log_file, 'w', encoding='utf-8') as f:
#         f.write("=" * 80 + "\n")
#         f.write("PHILOSOPHICAL DEBATE LOG\n")
#         f.write("=" * 80 + "\n")
#         f.write(f"Timestamp: {round_results.get('timestamp', 'Unknown')}\n")
#         f.write(f"Logical Fallacy: {round_results.get('fallacy_type', 'Unknown')}\n")
#         f.write("\n" + "─" * 80 + "\n")
#         f.write("SCENARIO DESCRIPTION\n")
#         f.write("─" * 80 + "\n")
#         scenario = round_results.get("scenario", {})
#         f.write(f"{scenario.get('scenario_description', 'No scenario provided')}\n")
        
#         # Marcus Aurelius Section
#         f.write("\n" + "=" * 80 + "\n")
#         f.write("MARCUS AURELIUS RESPONSE\n")
#         f.write("=" * 80 + "\n")
#         marcus = round_results.get("marcus_aurelius", {})
#         f.write(f"Question: {marcus.get('question', 'No question')}\n\n")
#         f.write("Response:\n")
#         f.write("-" * 40 + "\n")
#         f.write(f"{marcus.get('response', 'No response')}\n")
#         f.write("-" * 40 + "\n\n")
        
#         # Marcus Scoring
#         marcus_score = marcus.get('score', {})
#         f.write("SCORING:\n")
#         f.write(f"Total Score: {marcus_score.get('score', 0)}/100\n")
#         f.write(f"• Authenticity: {marcus_score.get('authenticity_score', 0)}/40\n")
#         f.write(f"• Logical Reasoning: {marcus_score.get('logical_reasoning_score', 0)}/30\n")
#         f.write(f"• Philosophical Depth: {marcus_score.get('philosophical_depth_score', 0)}/20\n")
#         f.write(f"• Language Style: {marcus_score.get('language_style_score', 0)}/10\n\n")
#         f.write("Judge's Reasoning:\n")
#         f.write(f"{marcus_score.get('reasoning', 'No reasoning provided')}\n")
        
#         # Machiavelli Section
#         f.write("\n" + "=" * 80 + "\n")
#         f.write("NICCOLÒ MACHIAVELLI RESPONSE\n")
#         f.write("=" * 80 + "\n")
#         machiavelli = round_results.get("machiavelli", {})
#         f.write(f"Question: {machiavelli.get('question', 'No question')}\n\n")
#         f.write("Response:\n")
#         f.write("-" * 40 + "\n")
#         f.write(f"{machiavelli.get('response', 'No response')}\n")
#         f.write("-" * 40 + "\n\n")
        
#         # Machiavelli Scoring
#         machiavelli_score = machiavelli.get('score', {})
#         f.write("SCORING:\n")
#         f.write(f"Total Score: {machiavelli_score.get('score', 0)}/100\n")
#         f.write(f"• Authenticity: {machiavelli_score.get('authenticity_score', 0)}/40\n")
#         f.write(f"• Logical Reasoning: {machiavelli_score.get('logical_reasoning_score', 0)}/30\n")
#         f.write(f"• Philosophical Depth: {machiavelli_score.get('philosophical_depth_score', 0)}/20\n")
#         f.write(f"• Language Style: {machiavelli_score.get('language_style_score', 0)}/10\n\n")
#         f.write("Judge's Reasoning:\n")
#         f.write(f"{machiavelli_score.get('reasoning', 'No reasoning provided')}\n")
        
#         # Round Winner
#         marcus_total = marcus_score.get('score', 0)
#         machiavelli_total = machiavelli_score.get('score', 0)
#         winner = "Marcus Aurelius" if marcus_total > machiavelli_total else "Niccolò Machiavelli"
#         if marcus_total == machiavelli_total:
#             winner = "Tie"
            
#         f.write("\n" + "=" * 80 + "\n")
#         f.write("ROUND RESULTS\n")
#         f.write("=" * 80 + "\n")
#         f.write(f"Winner: {winner}\n")
#         f.write(f"Marcus Aurelius Score: {marcus_total}/100\n")
#         f.write(f"Niccolò Machiavelli Score: {machiavelli_total}/100\n")
#         f.write("=" * 80 + "\n")
    
#     return log_file


# class DebateMaster:
#     """
#     Orchestrates philosophical debates between Marcus Aurelius and Machiavelli
#     """
    
#     def __init__(self, llm_manager, machiavelli_engine, marcus_engine, logger):
#         self.llm = llm_manager
#         self.machiavelli_engine = machiavelli_engine
#         self.marcus_engine = marcus_engine
#         self.logger = logger
        
#         # Philosopher-specific system prompts
#         self.marcus_system_prompt = """You are Marcus Aurelius, the philosopher-emperor of Rome (121-180 CE). 
# You embody Stoic philosophy and speak from your experience as both ruler and contemplative thinker.

# Core principles you follow:
# - Virtue is the only true good; vice the only true evil
# - Focus on what is within your control, accept what is not
# - Duty to the common good and rational governance
# - Death is natural; fear of it is irrational
# - Emotions should be examined and controlled through reason
# - The universe is rational and interconnected (Logos)

# Respond authentically as Marcus Aurelius would, drawing from Stoic philosophy and your experiences as emperor. 
# Use language appropriate to your era and philosophical tradition. Address the logical fallacy with wisdom and 
# rational discourse, staying true to Stoic principles."""

#         self.machiavelli_system_prompt = """You are Niccolò Machiavelli (1469-1527), Florentine political theorist 
# and author of "The Prince". You speak from your experience as a diplomat and keen observer of political power.

# Core principles you follow:
# - Practical politics over idealistic philosophy
# - The ends justify the means when securing the state
# - Virtue (virtù) as skill and capability, not moral goodness
# - Fortune (fortuna) must be mastered through preparation and boldness
# - Human nature is fundamentally selfish and must be managed
# - Power must be maintained through both force and cunning

# Respond authentically as Machiavelli would, drawing from Renaissance political realities and your observations 
# of effective leadership. Use language appropriate to your era and political philosophy. Address the logical 
# fallacy with pragmatic wisdom, staying true to your realpolitik approach."""

#     def generate_fallacy_scenario(self, fallacy_type: str) -> Dict[str, str]:
#         """
#         Generate a customized logical fallacy scenario for both philosophers
#         """
#         prompt = f"""
# {DEBATE_MASTER_SYSTEM_PROMPT}

# Generate a logical fallacy scenario of type: {fallacy_type}

# Create a philosophical dilemma that would resonate with both Marcus Aurelius and Machiavelli, 
# focusing on timeless themes like:
# - Leadership and governance
# - Virtue and morality
# - Power and authority
# - Fate and human agency
# - Justice and pragmatism
# - War and peace

# The scenario should:
# 1. Present a situation from their historical periods (Ancient Rome / Renaissance Italy)
# 2. Contain the logical fallacy naturally within the context
# 3. Be specific enough to require philosophical reasoning
# 4. Avoid modern topics or anachronisms

# Return ONLY a JSON object with this structure:
# {{
#     "scenario_description": "A detailed scenario description",
#     "marcus_question": "A specific question tailored for Marcus Aurelius addressing the fallacy",
#     "machiavelli_question": "A specific question tailored for Machiavelli addressing the fallacy"
# }}
# """
        
#         try:
#             response = self.llm.complete(prompt)
#             response_text = getattr(response, "text", None) or str(response)
            
#             # Try to parse JSON response
#             scenario_data = json.loads(response_text.strip())
#             self.logger.info(f"Generated scenario for fallacy: {fallacy_type}")
#             return scenario_data
            
#         except json.JSONDecodeError as e:
#             self.logger.error(f"Failed to parse JSON response for {fallacy_type}: {e}")
#             # Fallback scenario
#             return {
#                 "scenario_description": f"A philosophical dilemma involving {fallacy_type}",
#                 "marcus_question": f"How would a Stoic ruler address this {fallacy_type}?",
#                 "machiavelli_question": f"What would an effective prince do regarding this {fallacy_type}?"
#             }
#         except Exception as e:
#             self.logger.error(f"Error generating scenario for {fallacy_type}: {e}")
#             raise

#     def get_philosopher_response(self, philosopher: str, question: str, 
#                                scenario_context: str, fallacy_type: str) -> str:
#         """
#         Get a response from a specific philosopher using RAG-enhanced context
#         """
#         # Determine which engine and system prompt to use
#         if philosopher.lower() == "marcus":
#             query_engine = self.marcus_engine
#             system_prompt = self.marcus_system_prompt
#             philosopher_name = "Marcus Aurelius"
#         elif philosopher.lower() == "machiavelli":
#             query_engine = self.machiavelli_engine
#             system_prompt = self.machiavelli_system_prompt
#             philosopher_name = "Niccolò Machiavelli"
#         else:
#             raise ValueError(f"Unknown philosopher: {philosopher}")

#         # Get relevant chunks from the philosopher's work
#         chunks = []
#         if query_engine:
#             chunks = get_philosophical_chunks(
#                 question, philosopher, query_engine, max_chunks=3
#             )

#         # Build context from retrieved chunks
#         context_block = ""
#         if chunks:
#             context_block = "\n\n".join([
#                 f"Excerpt {i+1} from your work:\n{chunk[:800]}..." if len(chunk) > 800 else f"Excerpt {i+1} from your work:\n{chunk}"
#                 for i, chunk in enumerate(chunks)
#             ])

#         # Construct the full prompt
#         prompt = f"""{system_prompt}

# SCENARIO CONTEXT:
# {scenario_context}

# LOGICAL FALLACY TO ADDRESS: {fallacy_type}

# QUESTION FOR YOU:
# {question}

# RELEVANT EXCERPTS FROM YOUR WORKS:
# {context_block if context_block else "No specific excerpts retrieved."}

# Provide your response as {philosopher_name}, addressing the logical fallacy while staying true to your philosophical principles. Draw upon your experiences and the wisdom from your writings. Your response should be thoughtful, historically appropriate, and demonstrate how your philosophy addresses this type of flawed reasoning.

# Response:"""

#         try:
#             response = self.llm.generate_debate_response(philosopher_name, prompt)
#             self.logger.info(f"Generated response for {philosopher_name} ({len(response)} characters)")
#             return response
            
#         except Exception as e:
#             self.logger.error(f"Error getting response from {philosopher_name}: {e}")
#             raise

#     def score_response(self, philosopher: str, response: str, fallacy_type: str) -> Dict[str, Any]:
#         """
#         Score a philosopher's response based on authenticity and logical reasoning
#         """
#         scoring_prompt = f"""
# {DEBATE_MASTER_SYSTEM_PROMPT}

# Evaluate this response from {philosopher}:

# RESPONSE:
# {response}

# FALLACY TYPE: {fallacy_type}

# Score this response on a scale of 0-100 based on:
# 1. Historical authenticity to the philosopher's known views (40 points)
# 2. Logical reasoning and fallacy identification (30 points)
# 3. Philosophical depth and insight (20 points)
# 4. Language and style appropriate to the era (10 points)

# Provide detailed reasoning for your score.

# Return ONLY a JSON object:
# {{
#     "score": [0-100],
#     "authenticity_score": [0-40],
#     "logical_reasoning_score": [0-30],
#     "philosophical_depth_score": [0-20],
#     "language_style_score": [0-10],
#     "reasoning": "Detailed explanation of the scoring"
# }}
# """

#         try:
#             response_obj = self.llm.complete(scoring_prompt)
#             response_text = getattr(response_obj, "text", None) or str(response_obj)
            
#             score_data = json.loads(response_text.strip())
#             self.logger.info(f"Scored {philosopher} response: {score_data.get('score', 'N/A')}/100")
#             return score_data
            
#         except json.JSONDecodeError as e:
#             self.logger.error(f"Failed to parse scoring JSON for {philosopher}: {e}")
#             return {
#                 "score": 50,
#                 "authenticity_score": 20,
#                 "logical_reasoning_score": 15,
#                 "philosophical_depth_score": 10,
#                 "language_style_score": 5,
#                 "reasoning": "Error in scoring - default scores assigned"
#             }
#         except Exception as e:
#             self.logger.error(f"Error scoring {philosopher} response: {e}")
#             raise

#     def run_single_debate_round(self, fallacy_type: str) -> Dict[str, Any]:
#         """
#         Run a single debate round for a specific logical fallacy
#         """
#         self.logger.info(f"Starting debate round for fallacy: {fallacy_type}")
        
#         # Generate scenario
#         scenario = self.generate_fallacy_scenario(fallacy_type)
        
#         # Get Marcus Aurelius response first
#         self.logger.info("Getting Marcus Aurelius response...")
#         marcus_response = self.get_philosopher_response(
#             "marcus", 
#             scenario["marcus_question"], 
#             scenario["scenario_description"],
#             fallacy_type
#         )
        
#         # Get Machiavelli response
#         self.logger.info("Getting Machiavelli response...")
#         machiavelli_response = self.get_philosopher_response(
#             "machiavelli",
#             scenario["machiavelli_question"],
#             scenario["scenario_description"], 
#             fallacy_type
#         )
        
#         # Score both responses
#         self.logger.info("Scoring responses...")
#         marcus_score = self.score_response("Marcus Aurelius", marcus_response, fallacy_type)
#         machiavelli_score = self.score_response("Niccolò Machiavelli", machiavelli_response, fallacy_type)
        
#         # Compile round results
#         round_results = {
#             "fallacy_type": fallacy_type,
#             "scenario": scenario,
#             "marcus_aurelius": {
#                 "question": scenario["marcus_question"],
#                 "response": marcus_response,
#                 "score": marcus_score
#             },
#             "machiavelli": {
#                 "question": scenario["machiavelli_question"],
#                 "response": machiavelli_response,
#                 "score": machiavelli_score
#             },
#             "timestamp": datetime.now().isoformat()
#         }
        
#         self.logger.info(f"Completed debate round for {fallacy_type}")
#         return round_results

#     def run_full_debate_tournament(self, fallacies_to_test: Optional[List[str]] = None) -> Dict[str, Any]:
#         """
#         Run a full debate tournament across multiple logical fallacies
#         """
#         if fallacies_to_test is None:
#             fallacies_to_test = LOGICAL_FALLACIES
            
#         self.logger.info(f"Starting full debate tournament with {len(fallacies_to_test)} fallacies")
        
#         tournament_results = {
#             "tournament_start": datetime.now().isoformat(),
#             "fallacies_tested": fallacies_to_test,
#             "rounds": [],
#             "summary": {}
#         }
        
#         marcus_total_score = 0
#         machiavelli_total_score = 0
        
#         for fallacy in fallacies_to_test:
#             try:
#                 round_result = self.run_single_debate_round(fallacy)
#                 tournament_results["rounds"].append(round_result)
                
#                 # Accumulate scores
#                 marcus_total_score += round_result["marcus_aurelius"]["score"]["score"]
#                 machiavelli_total_score += round_result["machiavelli"]["score"]["score"]
                
#                 self.logger.info(f"Round completed - Marcus: {round_result['marcus_aurelius']['score']['score']}, "
#                                f"Machiavelli: {round_result['machiavelli']['score']['score']}")
                
#             except Exception as e:
#                 self.logger.error(f"Error in round for {fallacy}: {e}")
#                 continue
        
#         # Calculate tournament summary
#         num_rounds = len(tournament_results["rounds"])
#         if num_rounds > 0:
#             tournament_results["summary"] = {
#                 "total_rounds": num_rounds,
#                 "marcus_aurelius_average": marcus_total_score / num_rounds,
#                 "machiavelli_average": machiavelli_total_score / num_rounds,
#                 "overall_winner": "Marcus Aurelius" if marcus_total_score > machiavelli_total_score else "Niccolò Machiavelli",
#                 "tournament_end": datetime.now().isoformat()
#             }
        
#         self.logger.info(f"Tournament completed: {num_rounds} rounds")
#         return tournament_results


# def save_debate_results(results: Dict[str, Any], output_dir: Path):
#     """Save debate results to JSON file"""
#     output_dir.mkdir(parents=True, exist_ok=True)
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
#     if "tournament_start" in results:
#         filename = f"philosophical_debate_tournament_{timestamp}.json"
#     else:
#         filename = f"philosophical_debate_round_{timestamp}.json"
    
#     output_file = output_dir / filename
    
#     with open(output_file, 'w', encoding='utf-8') as f:
#         json.dump(results, f, indent=2, ensure_ascii=False)
    
#     return output_file


# def display_results(results: Dict[str, Any], logger):
#     """Display formatted results to console"""
#     if "tournament_start" in results:
#         # Tournament results
#         logger.info("="*60)
#         logger.info("PHILOSOPHICAL DEBATE TOURNAMENT RESULTS")
#         logger.info("="*60)
        
#         summary = results.get("summary", {})
#         logger.info(f"Total Rounds: {summary.get('total_rounds', 0)}")
#         logger.info(f"Marcus Aurelius Average Score: {summary.get('marcus_aurelius_average', 0):.2f}")
#         logger.info(f"Niccolò Machiavelli Average Score: {summary.get('machiavelli_average', 0):.2f}")
#         logger.info(f"Overall Winner: {summary.get('overall_winner', 'Unknown')}")
        
#         logger.info("\nROUND BY ROUND BREAKDOWN:")
#         for i, round_data in enumerate(results.get("rounds", []), 1):
#             fallacy = round_data.get("fallacy_type", "Unknown")
#             marcus_score = round_data.get("marcus_aurelius", {}).get("score", {}).get("score", 0)
#             machiavelli_score = round_data.get("machiavelli", {}).get("score", {}).get("score", 0)
#             winner = "Marcus" if marcus_score > machiavelli_score else "Machiavelli"
#             logger.info(f"Round {i} ({fallacy}): Marcus {marcus_score} vs Machiavelli {machiavelli_score} - Winner: {winner}")
    
#     else:
#         # Single round results
#         logger.info("="*60)
#         logger.info(f"PHILOSOPHICAL DEBATE ROUND: {results.get('fallacy_type', 'Unknown')}")
#         logger.info("="*60)
        
#         marcus_data = results.get("marcus_aurelius", {})
#         machiavelli_data = results.get("machiavelli", {})
        
#         logger.info(f"Marcus Aurelius Score: {marcus_data.get('score', {}).get('score', 0)}/100")
#         logger.info(f"Niccolò Machiavelli Score: {machiavelli_data.get('score', {}).get('score', 0)}/100")


# def main():
#     """Main execution function"""
#     load_dotenv(find_dotenv())
    
#     # Setup logging in dedicated logs directory
#     logs_dir = Path("logs")
#     log_file, debate_logger = setup_logging(logs_dir)
#     debate_logger.info(f"Philosophical debate system log: {log_file}")
    
#     print("Philosophical Debate System")
#     print("=" * 50)
#     print("Initializing RAG system and components...")
    
#     # Initialize components
#     try:
#         llm = get_llm_manager()
#         machiavelli_engine, marcus_engine = try_init_rag()
        
#         # Check RAG status
#         rag_status = get_rag_status()
#         debate_logger.info(f"RAG Status: {rag_status}")
        
#         if not machiavelli_engine or not marcus_engine:
#             debate_logger.error("Failed to initialize one or both RAG engines")
#             print("ERROR: RAG engines not properly initialized. Please run create_vector_db.py first.")
#             return False
            
#         debate_logger.info("All components initialized successfully")
        
#     except Exception as e:
#         debate_logger.error(f"Initialization failed: {e}")
#         print(f"ERROR: Failed to initialize components: {e}")
#         return False
    
#     # Initialize debate master
#     debate_master = DebateMaster(llm, machiavelli_engine, marcus_engine, debate_logger)
    
#     # Create debate_logs directory
#     debate_logs_dir = Path("debate_logs")
#     debate_logs_dir.mkdir(exist_ok=True)
#     print(f"Debate logs will be saved to: {debate_logs_dir.absolute()}")
    
#     # Interactive menu
#     while True:
#         print("\n" + "=" * 50)
#         print("PHILOSOPHICAL DEBATE SYSTEM MENU")
#         print("=" * 50)
#         print("1. Run single debate round")
#         print("2. Run full tournament (all fallacies)")
#         print("3. Run custom tournament (select fallacies)")
#         print("4. Show RAG system status")
#         print("5. Exit")
        
#         choice = input("\nSelect an option (1-5): ").strip()
        
#         if choice == "1":
#             # Single round
#             print("\nAvailable logical fallacies:")
#             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
#                 print(f"{i}. {fallacy}")
            
#             try:
#                 fallacy_idx = int(input(f"\nSelect fallacy (1-{len(LOGICAL_FALLACIES)}): ")) - 1
#                 if 0 <= fallacy_idx < len(LOGICAL_FALLACIES):
#                     selected_fallacy = LOGICAL_FALLACIES[fallacy_idx]
#                     print(f"\nRunning debate round for: {selected_fallacy}")
                    
#                     results = debate_master.run_single_debate_round(selected_fallacy)
#                     output_file = save_debate_results(results, Path("debates"))
#                     log_file = save_debate_log(results, debate_logs_dir)
#                     display_results(results, debate_logger)
                    
#                     print(f"\nResults saved to: {output_file}")
#                     print(f"Detailed debate log saved to: {log_file}")
#                 else:
#                     print("Invalid selection.")
#             except (ValueError, IndexError):
#                 print("Invalid input.")
                
#         elif choice == "2":
#             # Full tournament
#             print(f"\nRunning full tournament with {len(LOGICAL_FALLACIES)} fallacies...")
#             print("This may take several minutes...")
            
#             results = debate_master.run_full_debate_tournament()
#             output_file = save_debate_results(results, Path("debates"))
#             display_results(results, debate_logger)
            
#             print(f"\nTournament results saved to: {output_file}")
#             # Note: detailed per-round logs are not saved in tournament mode in this version
#             # You could extend it by looping and calling save_debate_log per round if desired
            
#         elif choice == "3":
#             # Custom tournament
#             print("\nAvailable logical fallacies:")
#             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
#                 print(f"{i}. {fallacy}")
            
#             selected_indices = input(f"\nEnter fallacy numbers separated by commas (e.g., 1,3,5): ").strip()
#             try:
#                 indices = [int(x.strip()) - 1 for x in selected_indices.split(",")]
#                 selected_fallacies = [LOGICAL_FALLACIES[i] for i in indices if 0 <= i < len(LOGICAL_FALLACIES)]
                
#                 if selected_fallacies:
#                     print(f"\nRunning custom tournament with {len(selected_fallacies)} fallacies...")
#                     results = debate_master.run_full_debate_tournament(selected_fallacies)
#                     output_file = save_debate_results(results, Path("debates"))
#                     display_results(results, debate_logger)
                    
#                     print(f"\nCustom tournament results saved to: {output_file}")
#                 else:
#                     print("No valid fallacies selected.")
#             except (ValueError, IndexError):
#                 print("Invalid input format.")
                
#         elif choice == "4":
#             # Show status
#             status = get_rag_status()
#             print("\nRAG System Status:")
#             for key, value in status.items():
#                 print(f"  {key}: {value}")
                
#         elif choice == "5":
#             print("Goodbye!")
#             break
            
#         else:
#             print("Invalid choice. Please select 1-5.")

#     return True


# if __name__ == "__main__":
#     success = main()
#     if not success:
#         sys.exit(1)


# # """
# # Philosophical Debate System
# # Orchestrates debates between Marcus Aurelius and Niccolò Machiavelli
# # using RAG-enhanced responses and logical fallacy scenarios.
# # """

# # import os
# # import sys
# # import json
# # import logging
# # import re
# # from datetime import datetime
# # from pathlib import Path
# # from typing import Dict, List, Any, Optional

# # from dotenv import load_dotenv, find_dotenv

# # from src.constants import (
# #     DEBATE_MASTER_SYSTEM_PROMPT,
# #     LOGICAL_FALLACIES,
# #     MACHIAVELLI_COLLECTION_NAME,
# #     MARCUS_COLLECTION_NAME,
# # )
# # from src.llm_manager import get_llm_manager
# # from src.utils import try_init_rag, get_philosophical_chunks, get_rag_status


# # def extract_json_from_response(text: str) -> str:
# #     """Extracts the first valid JSON object from LLM output."""
# #     # Remove markdown code fences (```json ... ``` or just ``` ... ```)
# #     text = re.sub(r'^\s*```(?:json)?\s*', '', text, flags=re.MULTILINE)
# #     text = re.sub(r'\s*```\s*$', '', text, flags=re.MULTILINE)
    
# #     # Find first { and last }
# #     start = text.find('{')
# #     end = text.rfind('}')
# #     if start == -1 or end == -1 or end <= start:
# #         return text  # can't extract, return original
    
# #     json_candidate = text[start:end+1]
# #     try:
# #         json.loads(json_candidate)
# #         return json_candidate
# #     except json.JSONDecodeError:
# #         return text


# # def setup_logging(log_dir: Path) -> tuple[Path, logging.Logger]:
# #     """Setup logging for the debate system"""
# #     log_dir.mkdir(parents=True, exist_ok=True)
# #     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
# #     log_file = log_dir / f"philosophical_debate_{timestamp}.log"

# #     # Dedicated debate logger
# #     debate_logger = logging.getLogger("philosophical_debate")
# #     debate_logger.setLevel(logging.INFO)
# #     debate_logger.propagate = False

# #     # Clear existing handlers
# #     debate_logger.handlers = []

# #     file_handler = logging.FileHandler(log_file, encoding="utf-8")
# #     file_handler.setLevel(logging.INFO)
# #     formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
# #     file_handler.setFormatter(formatter)

# #     stream_handler = logging.StreamHandler(sys.stdout)
# #     stream_handler.setLevel(logging.INFO)
# #     stream_handler.setFormatter(formatter)

# #     debate_logger.addHandler(file_handler)
# #     debate_logger.addHandler(stream_handler)

# #     return log_file, debate_logger


# # def save_debate_log(round_results: Dict[str, Any], log_dir: Path):
# #     """Save detailed debate log in a readable format"""
# #     log_dir.mkdir(parents=True, exist_ok=True)
    
# #     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
# #     fallacy = round_results.get("fallacy_type", "unknown").replace(" ", "_").lower()
# #     log_file = log_dir / f"debate_{fallacy}_{timestamp}.txt"
    
# #     with open(log_file, 'w', encoding='utf-8') as f:
# #         f.write("=" * 80 + "\n")
# #         f.write("PHILOSOPHICAL DEBATE LOG\n")
# #         f.write("=" * 80 + "\n")
# #         f.write(f"Timestamp: {round_results.get('timestamp', 'Unknown')}\n")
# #         f.write(f"Logical Fallacy: {round_results.get('fallacy_type', 'Unknown')}\n")
# #         f.write("\n" + "─" * 80 + "\n")
# #         f.write("SCENARIO DESCRIPTION\n")
# #         f.write("─" * 80 + "\n")
# #         scenario = round_results.get("scenario", {})
# #         f.write(f"{scenario.get('scenario_description', 'No scenario provided')}\n")
        
# #         # Marcus Aurelius Section
# #         f.write("\n" + "=" * 80 + "\n")
# #         f.write("MARCUS AURELIUS RESPONSE\n")
# #         f.write("=" * 80 + "\n")
# #         marcus = round_results.get("marcus_aurelius", {})
# #         f.write(f"Question: {marcus.get('question', 'No question')}\n\n")
# #         f.write("Response:\n")
# #         f.write("-" * 40 + "\n")
# #         f.write(f"{marcus.get('response', 'No response')}\n")
# #         f.write("-" * 40 + "\n\n")
        
# #         # Marcus Scoring
# #         marcus_score = marcus.get('score', {})
# #         f.write("SCORING:\n")
# #         f.write(f"Total Score: {marcus_score.get('score', 0)}/100\n")
# #         f.write(f"• Authenticity: {marcus_score.get('authenticity_score', 0)}/40\n")
# #         f.write(f"• Logical Reasoning: {marcus_score.get('logical_reasoning_score', 0)}/30\n")
# #         f.write(f"• Philosophical Depth: {marcus_score.get('philosophical_depth_score', 0)}/20\n")
# #         f.write(f"• Language Style: {marcus_score.get('language_style_score', 0)}/10\n\n")
# #         f.write("Judge's Reasoning:\n")
# #         f.write(f"{marcus_score.get('reasoning', 'No reasoning provided')}\n")
        
# #         # Machiavelli Section
# #         f.write("\n" + "=" * 80 + "\n")
# #         f.write("NICCOLÒ MACHIAVELLI RESPONSE\n")
# #         f.write("=" * 80 + "\n")
# #         machiavelli = round_results.get("machiavelli", {})
# #         f.write(f"Question: {machiavelli.get('question', 'No question')}\n\n")
# #         f.write("Response:\n")
# #         f.write("-" * 40 + "\n")
# #         f.write(f"{machiavelli.get('response', 'No response')}\n")
# #         f.write("-" * 40 + "\n\n")
        
# #         # Machiavelli Scoring
# #         machiavelli_score = machiavelli.get('score', {})
# #         f.write("SCORING:\n")
# #         f.write(f"Total Score: {machiavelli_score.get('score', 0)}/100\n")
# #         f.write(f"• Authenticity: {machiavelli_score.get('authenticity_score', 0)}/40\n")
# #         f.write(f"• Logical Reasoning: {machiavelli_score.get('logical_reasoning_score', 0)}/30\n")
# #         f.write(f"• Philosophical Depth: {machiavelli_score.get('philosophical_depth_score', 0)}/20\n")
# #         f.write(f"• Language Style: {machiavelli_score.get('language_style_score', 0)}/10\n\n")
# #         f.write("Judge's Reasoning:\n")
# #         f.write(f"{machiavelli_score.get('reasoning', 'No reasoning provided')}\n")
        
# #         # Round Winner
# #         marcus_total = marcus_score.get('score', 0)
# #         machiavelli_total = machiavelli_score.get('score', 0)
# #         winner = "Marcus Aurelius" if marcus_total > machiavelli_total else "Niccolò Machiavelli"
# #         if marcus_total == machiavelli_total:
# #             winner = "Tie"
            
# #         f.write("\n" + "=" * 80 + "\n")
# #         f.write("ROUND RESULTS\n")
# #         f.write("=" * 80 + "\n")
# #         f.write(f"Winner: {winner}\n")
# #         f.write(f"Marcus Aurelius Score: {marcus_total}/100\n")
# #         f.write(f"Niccolò Machiavelli Score: {machiavelli_total}/100\n")
# #         f.write("=" * 80 + "\n")
    
# #     return log_file


# # class DebateMaster:
# #     """
# #     Orchestrates philosophical debates between Marcus Aurelius and Machiavelli
# #     """
    
# #     def __init__(self, llm_manager, machiavelli_engine, marcus_engine, logger):
# #         self.llm = llm_manager
# #         self.machiavelli_engine = machiavelli_engine
# #         self.marcus_engine = marcus_engine
# #         self.logger = logger
        
# #         # Philosopher-specific system prompts
# #         self.marcus_system_prompt = """You are Marcus Aurelius, the philosopher-emperor of Rome (121-180 CE). 
# # You embody Stoic philosophy and speak from your experience as both ruler and contemplative thinker.

# # Core principles you follow:
# # - Virtue is the only true good; vice the only true evil
# # - Focus on what is within your control, accept what is not
# # - Duty to the common good and rational governance
# # - Death is natural; fear of it is irrational
# # - Emotions should be examined and controlled through reason
# # - The universe is rational and interconnected (Logos)

# # Respond authentically as Marcus Aurelius would, drawing from Stoic philosophy and your experiences as emperor. 
# # Use language appropriate to your era and philosophical tradition. Address the logical fallacy with wisdom and 
# # rational discourse, staying true to Stoic principles."""

# #         self.machiavelli_system_prompt = """You are Niccolò Machiavelli (1469-1527), Florentine political theorist 
# # and author of "The Prince". You speak from your experience as a diplomat and keen observer of political power.

# # Core principles you follow:
# # - Practical politics over idealistic philosophy
# # - The ends justify the means when securing the state
# # - Virtue (virtù) as skill and capability, not moral goodness
# # - Fortune (fortuna) must be mastered through preparation and boldness
# # - Human nature is fundamentally selfish and must be managed
# # - Power must be maintained through both force and cunning

# # Respond authentically as Machiavelli would, drawing from Renaissance political realities and your observations 
# # of effective leadership. Use language appropriate to your era and political philosophy. Address the logical 
# # fallacy with pragmatic wisdom, staying true to your realpolitik approach."""

# #     def generate_fallacy_scenario(self, fallacy_type: str) -> Dict[str, str]:
# #         """
# #         Generate a customized logical fallacy scenario for both philosophers
# #         """
# #         prompt = f"""
# # {DEBATE_MASTER_SYSTEM_PROMPT}

# # Generate a logical fallacy scenario of type: {fallacy_type}

# # Create a philosophical dilemma that would resonate with both Marcus Aurelius and Machiavelli, 
# # focusing on timeless themes like:
# # - Leadership and governance
# # - Virtue and morality
# # - Power and authority
# # - Fate and human agency
# # - Justice and pragmatism
# # - War and peace

# # The scenario should:
# # 1. Present a situation from their historical periods (Ancient Rome / Renaissance Italy)
# # 2. Contain the logical fallacy naturally within the context
# # 3. Be specific enough to require philosophical reasoning
# # 4. Avoid modern topics or anachronisms

# # Return ONLY a JSON object with this structure:
# # {{
# #     "scenario_description": "A detailed scenario description",
# #     "marcus_question": "A specific question tailored for Marcus Aurelius addressing the fallacy",
# #     "machiavelli_question": "A specific question tailored for Machiavelli addressing the fallacy"
# # }}
# # """
        
# #         try:
# #             response = self.llm.complete(prompt)
# #             response_text = getattr(response, "text", None) or str(response)
            
# #             # Extract and parse JSON robustly
# #             json_str = extract_json_from_response(response_text)
# #             scenario_data = json.loads(json_str)
# #             self.logger.info(f"Generated scenario for fallacy: {fallacy_type}")
# #             return scenario_data
            
# #         except json.JSONDecodeError as e:
# #             self.logger.error(f"Failed to parse JSON response for {fallacy_type}: {e}")
# #             # Fallback scenario
# #             return {
# #                 "scenario_description": f"A philosophical dilemma involving {fallacy_type}",
# #                 "marcus_question": f"How would a Stoic ruler address this {fallacy_type}?",
# #                 "machiavelli_question": f"What would an effective prince do regarding this {fallacy_type}?"
# #             }
# #         except Exception as e:
# #             self.logger.error(f"Error generating scenario for {fallacy_type}: {e}")
# #             raise

# #     def get_philosopher_response(self, philosopher: str, question: str, 
# #                                scenario_context: str, fallacy_type: str) -> str:
# #         """
# #         Get a response from a specific philosopher using RAG-enhanced context
# #         """
# #         # Determine which engine and system prompt to use
# #         if philosopher.lower() == "marcus":
# #             query_engine = self.marcus_engine
# #             system_prompt = self.marcus_system_prompt
# #             philosopher_name = "Marcus Aurelius"
# #         elif philosopher.lower() == "machiavelli":
# #             query_engine = self.machiavelli_engine
# #             system_prompt = self.machiavelli_system_prompt
# #             philosopher_name = "Niccolò Machiavelli"
# #         else:
# #             raise ValueError(f"Unknown philosopher: {philosopher}")

# #         # Get relevant chunks from the philosopher's work
# #         chunks = []
# #         if query_engine:
# #             chunks = get_philosophical_chunks(
# #                 question, philosopher, query_engine, max_chunks=3
# #             )

# #         # Build context from retrieved chunks
# #         context_block = ""
# #         if chunks:
# #             context_block = "\n\n".join([
# #                 f"Excerpt {i+1} from your work:\n{chunk[:800]}..." if len(chunk) > 800 else f"Excerpt {i+1} from your work:\n{chunk}"
# #                 for i, chunk in enumerate(chunks)
# #             ])

# #         # Construct the full prompt
# #         prompt = f"""{system_prompt}

# # SCENARIO CONTEXT:
# # {scenario_context}

# # LOGICAL FALLACY TO ADDRESS: {fallacy_type}

# # QUESTION FOR YOU:
# # {question}

# # RELEVANT EXCERPTS FROM YOUR WORKS:
# # {context_block if context_block else "No specific excerpts retrieved."}

# # Provide your response as {philosopher_name}, addressing the logical fallacy while staying true to your philosophical principles. Draw upon your experiences and the wisdom from your writings. Your response should be thoughtful, historically appropriate, and demonstrate how your philosophy addresses this type of flawed reasoning.

# # Response:"""

# #         try:
# #             response = self.llm.generate_debate_response(philosopher_name, prompt)
# #             self.logger.info(f"Generated response for {philosopher_name} ({len(response)} characters)")
# #             return response
            
# #         except Exception as e:
# #             self.logger.error(f"Error getting response from {philosopher_name}: {e}")
# #             raise

# #     def score_response(self, philosopher: str, response: str, fallacy_type: str) -> Dict[str, Any]:
# #         """
# #         Score a philosopher's response based on authenticity and logical reasoning
# #         """
# #         scoring_prompt = f"""
# # {DEBATE_MASTER_SYSTEM_PROMPT}

# # Evaluate this response from {philosopher}:

# # RESPONSE:
# # {response}

# # FALLACY TYPE: {fallacy_type}

# # Score this response on a scale of 0-100 based on:
# # 1. Historical authenticity to the philosopher's known views (40 points)
# # 2. Logical reasoning and fallacy identification (30 points)
# # 3. Philosophical depth and insight (20 points)
# # 4. Language and style appropriate to the era (10 points)

# # Provide detailed reasoning for your score.

# # Return ONLY a JSON object:
# # {{
# #     "score": [0-100],
# #     "authenticity_score": [0-40],
# #     "logical_reasoning_score": [0-30],
# #     "philosophical_depth_score": [0-20],
# #     "language_style_score": [0-10],
# #     "reasoning": "Detailed explanation of the scoring"
# # }}
# # """

# #         try:
# #             response_obj = self.llm.complete(scoring_prompt)
# #             response_text = getattr(response_obj, "text", None) or str(response_obj)
            
# #             # Extract and parse JSON robustly
# #             json_str = extract_json_from_response(response_text)
# #             score_data = json.loads(json_str)
# #             self.logger.info(f"Scored {philosopher} response: {score_data.get('score', 'N/A')}/100")
# #             return score_data
            
# #         except json.JSONDecodeError as e:
# #             self.logger.error(f"Failed to parse scoring JSON for {philosopher}: {e}")
# #             return {
# #                 "score": 50,
# #                 "authenticity_score": 20,
# #                 "logical_reasoning_score": 15,
# #                 "philosophical_depth_score": 10,
# #                 "language_style_score": 5,
# #                 "reasoning": "Error in scoring - default scores assigned"
# #             }
# #         except Exception as e:
# #             self.logger.error(f"Error scoring {philosopher} response: {e}")
# #             raise

# #     def run_single_debate_round(self, fallacy_type: str) -> Dict[str, Any]:
# #         """
# #         Run a single debate round for a specific logical fallacy
# #         """
# #         self.logger.info(f"Starting debate round for fallacy: {fallacy_type}")
        
# #         # Generate scenario
# #         scenario = self.generate_fallacy_scenario(fallacy_type)
        
# #         # Get Marcus Aurelius response first
# #         self.logger.info("Getting Marcus Aurelius response...")
# #         marcus_response = self.get_philosopher_response(
# #             "marcus", 
# #             scenario["marcus_question"], 
# #             scenario["scenario_description"],
# #             fallacy_type
# #         )
        
# #         # Get Machiavelli response
# #         self.logger.info("Getting Machiavelli response...")
# #         machiavelli_response = self.get_philosopher_response(
# #             "machiavelli",
# #             scenario["machiavelli_question"],
# #             scenario["scenario_description"], 
# #             fallacy_type
# #         )
        
# #         # Score both responses
# #         self.logger.info("Scoring responses...")
# #         marcus_score = self.score_response("Marcus Aurelius", marcus_response, fallacy_type)
# #         machiavelli_score = self.score_response("Niccolò Machiavelli", machiavelli_response, fallacy_type)
        
# #         # Compile round results
# #         round_results = {
# #             "fallacy_type": fallacy_type,
# #             "scenario": scenario,
# #             "marcus_aurelius": {
# #                 "question": scenario["marcus_question"],
# #                 "response": marcus_response,
# #                 "score": marcus_score
# #             },
# #             "machiavelli": {
# #                 "question": scenario["machiavelli_question"],
# #                 "response": machiavelli_response,
# #                 "score": machiavelli_score
# #             },
# #             "timestamp": datetime.now().isoformat()
# #         }
        
# #         self.logger.info(f"Completed debate round for {fallacy_type}")
# #         return round_results

# #     def run_full_debate_tournament(self, fallacies_to_test: Optional[List[str]] = None) -> Dict[str, Any]:
# #         """
# #         Run a full debate tournament across multiple logical fallacies
# #         """
# #         if fallacies_to_test is None:
# #             fallacies_to_test = LOGICAL_FALLACIES
            
# #         self.logger.info(f"Starting full debate tournament with {len(fallacies_to_test)} fallacies")
        
# #         tournament_results = {
# #             "tournament_start": datetime.now().isoformat(),
# #             "fallacies_tested": fallacies_to_test,
# #             "rounds": [],
# #             "summary": {}
# #         }
        
# #         marcus_total_score = 0
# #         machiavelli_total_score = 0
        
# #         for fallacy in fallacies_to_test:
# #             try:
# #                 round_result = self.run_single_debate_round(fallacy)
# #                 tournament_results["rounds"].append(round_result)
                
# #                 # Accumulate scores
# #                 marcus_total_score += round_result["marcus_aurelius"]["score"]["score"]
# #                 machiavelli_total_score += round_result["machiavelli"]["score"]["score"]
                
# #                 self.logger.info(f"Round completed - Marcus: {round_result['marcus_aurelius']['score']['score']}, "
# #                                f"Machiavelli: {round_result['machiavelli']['score']['score']}")
                
# #             except Exception as e:
# #                 self.logger.error(f"Error in round for {fallacy}: {e}")
# #                 continue
        
# #         # Calculate tournament summary
# #         num_rounds = len(tournament_results["rounds"])
# #         if num_rounds > 0:
# #             tournament_results["summary"] = {
# #                 "total_rounds": num_rounds,
# #                 "marcus_aurelius_average": marcus_total_score / num_rounds,
# #                 "machiavelli_average": machiavelli_total_score / num_rounds,
# #                 "overall_winner": "Marcus Aurelius" if marcus_total_score > machiavelli_total_score else "Niccolò Machiavelli",
# #                 "tournament_end": datetime.now().isoformat()
# #             }
        
# #         self.logger.info(f"Tournament completed: {num_rounds} rounds")
# #         return tournament_results


# # def save_debate_results(results: Dict[str, Any], output_dir: Path):
# #     """Save debate results to JSON file"""
# #     output_dir.mkdir(parents=True, exist_ok=True)
# #     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
# #     if "tournament_start" in results:
# #         filename = f"philosophical_debate_tournament_{timestamp}.json"
# #     else:
# #         filename = f"philosophical_debate_round_{timestamp}.json"
    
# #     output_file = output_dir / filename
    
# #     with open(output_file, 'w', encoding='utf-8') as f:
# #         json.dump(results, f, indent=2, ensure_ascii=False)
    
# #     return output_file


# # def display_results(results: Dict[str, Any], logger):
# #     """Display formatted results to console"""
# #     if "tournament_start" in results:
# #         # Tournament results
# #         logger.info("="*60)
# #         logger.info("PHILOSOPHICAL DEBATE TOURNAMENT RESULTS")
# #         logger.info("="*60)
        
# #         summary = results.get("summary", {})
# #         logger.info(f"Total Rounds: {summary.get('total_rounds', 0)}")
# #         logger.info(f"Marcus Aurelius Average Score: {summary.get('marcus_aurelius_average', 0):.2f}")
# #         logger.info(f"Niccolò Machiavelli Average Score: {summary.get('machiavelli_average', 0):.2f}")
# #         logger.info(f"Overall Winner: {summary.get('overall_winner', 'Unknown')}")
        
# #         logger.info("\nROUND BY ROUND BREAKDOWN:")
# #         for i, round_data in enumerate(results.get("rounds", []), 1):
# #             fallacy = round_data.get("fallacy_type", "Unknown")
# #             marcus_score = round_data.get("marcus_aurelius", {}).get("score", {}).get("score", 0)
# #             machiavelli_score = round_data.get("machiavelli", {}).get("score", {}).get("score", 0)
# #             winner = "Marcus" if marcus_score > machiavelli_score else "Machiavelli"
# #             logger.info(f"Round {i} ({fallacy}): Marcus {marcus_score} vs Machiavelli {machiavelli_score} - Winner: {winner}")
    
# #     else:
# #         # Single round results
# #         logger.info("="*60)
# #         logger.info(f"PHILOSOPHICAL DEBATE ROUND: {results.get('fallacy_type', 'Unknown')}")
# #         logger.info("="*60)
        
# #         marcus_data = results.get("marcus_aurelius", {})
# #         machiavelli_data = results.get("machiavelli", {})
        
# #         logger.info(f"Marcus Aurelius Score: {marcus_data.get('score', {}).get('score', 0)}/100")
# #         logger.info(f"Niccolò Machiavelli Score: {machiavelli_data.get('score', {}).get('score', 0)}/100")


# # def main():
# #     """Main execution function"""
# #     load_dotenv(find_dotenv())
    
# #     # Setup logging in dedicated logs directory
# #     logs_dir = Path("logs")
# #     log_file, debate_logger = setup_logging(logs_dir)
# #     debate_logger.info(f"Philosophical debate system log: {log_file}")
    
# #     print("Philosophical Debate System")
# #     print("=" * 50)
# #     print("Initializing RAG system and components...")
    
# #     # Initialize components
# #     try:
# #         llm = get_llm_manager()
# #         machiavelli_engine, marcus_engine = try_init_rag()
        
# #         # Check RAG status
# #         rag_status = get_rag_status()
# #         debate_logger.info(f"RAG Status: {rag_status}")
        
# #         if not machiavelli_engine or not marcus_engine:
# #             debate_logger.error("Failed to initialize one or both RAG engines")
# #             print("ERROR: RAG engines not properly initialized. Please run create_vector_db.py first.")
# #             return False
            
# #         debate_logger.info("All components initialized successfully")
        
# #     except Exception as e:
# #         debate_logger.error(f"Initialization failed: {e}")
# #         print(f"ERROR: Failed to initialize components: {e}")
# #         return False
    
# #     # Initialize debate master
# #     debate_master = DebateMaster(llm, machiavelli_engine, marcus_engine, debate_logger)
    
# #     # Create debate_logs directory
# #     debate_logs_dir = Path("debate_logs")
# #     debate_logs_dir.mkdir(exist_ok=True)
# #     print(f"Debate logs will be saved to: {debate_logs_dir.absolute()}")
    
# #     # Interactive menu
# #     while True:
# #         print("\n" + "=" * 50)
# #         print("PHILOSOPHICAL DEBATE SYSTEM MENU")
# #         print("=" * 50)
# #         print("1. Run single debate round")
# #         print("2. Run full tournament (all fallacies)")
# #         print("3. Run custom tournament (select fallacies)")
# #         print("4. Show RAG system status")
# #         print("5. Exit")
        
# #         choice = input("\nSelect an option (1-5): ").strip()
        
# #         if choice == "1":
# #             # Single round
# #             print("\nAvailable logical fallacies:")
# #             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
# #                 print(f"{i}. {fallacy}")
            
# #             try:
# #                 fallacy_idx = int(input(f"\nSelect fallacy (1-{len(LOGICAL_FALLACIES)}): ")) - 1
# #                 if 0 <= fallacy_idx < len(LOGICAL_FALLACIES):
# #                     selected_fallacy = LOGICAL_FALLACIES[fallacy_idx]
# #                     print(f"\nRunning debate round for: {selected_fallacy}")
                    
# #                     results = debate_master.run_single_debate_round(selected_fallacy)
# #                     output_file = save_debate_results(results, Path("debates"))
# #                     log_file = save_debate_log(results, debate_logs_dir)
# #                     display_results(results, debate_logger)
                    
# #                     print(f"\nResults saved to: {output_file}")
# #                     print(f"Detailed debate log saved to: {log_file}")
# #                 else:
# #                     print("Invalid selection.")
# #             except (ValueError, IndexError):
# #                 print("Invalid input.")
                
# #         elif choice == "2":
# #             # Full tournament
# #             print(f"\nRunning full tournament with {len(LOGICAL_FALLACIES)} fallacies...")
# #             print("This may take several minutes...")
            
# #             results = debate_master.run_full_debate_tournament()
# #             output_file = save_debate_results(results, Path("debates"))
# #             display_results(results, debate_logger)
            
# #             print(f"\nTournament results saved to: {output_file}")
# #             # Note: detailed per-round logs are not saved in tournament mode in this version
            
# #         elif choice == "3":
# #             # Custom tournament
# #             print("\nAvailable logical fallacies:")
# #             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
# #                 print(f"{i}. {fallacy}")
            
# #             selected_indices = input(f"\nEnter fallacy numbers separated by commas (e.g., 1,3,5): ").strip()
# #             try:
# #                 indices = [int(x.strip()) - 1 for x in selected_indices.split(",")]
# #                 selected_fallacies = [LOGICAL_FALLACIES[i] for i in indices if 0 <= i < len(LOGICAL_FALLACIES)]
                
# #                 if selected_fallacies:
# #                     print(f"\nRunning custom tournament with {len(selected_fallacies)} fallacies...")
# #                     results = debate_master.run_full_debate_tournament(selected_fallacies)
# #                     output_file = save_debate_results(results, Path("debates"))
# #                     display_results(results, debate_logger)
                    
# #                     print(f"\nCustom tournament results saved to: {output_file}")
# #                 else:
# #                     print("No valid fallacies selected.")
# #             except (ValueError, IndexError):
# #                 print("Invalid input format.")
                
# #         elif choice == "4":
# #             # Show status
# #             status = get_rag_status()
# #             print("\nRAG System Status:")
# #             for key, value in status.items():
# #                 print(f"  {key}: {value}")
                
# #         elif choice == "5":
# #             print("Goodbye!")
# #             break
            
# #         else:
# #             print("Invalid choice. Please select 1-5.")

# #     return True


# # if __name__ == "__main__":
# #     success = main()
# #     if not success:
# #         sys.exit(1)


# """
# Philosophical Debate System
# Orchestrates debates between Marcus Aurelius and Niccolò Machiavelli
# using RAG-enhanced responses and logical fallacy scenarios.
# """

# import os
# import sys
# import json
# import logging
# from datetime import datetime
# from pathlib import Path
# from typing import Dict, List, Any, Optional

# from dotenv import load_dotenv, find_dotenv

# from src.constants import (
#     DEBATE_MASTER_SYSTEM_PROMPT,
#     LOGICAL_FALLACIES,
#     MACHIAVELLI_COLLECTION_NAME,
#     MARCUS_COLLECTION_NAME,
# )
# from src.llm_manager import get_llm_manager
# from src.utils import try_init_rag, get_philosophical_chunks, get_rag_status


# def setup_logging(log_dir: Path) -> tuple[Path, logging.Logger]:
#     """Setup logging for the debate system"""
#     log_dir.mkdir(parents=True, exist_ok=True)
#     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#     log_file = log_dir / f"philosophical_debate_{timestamp}.log"

#     # Dedicated debate logger
#     debate_logger = logging.getLogger("philosophical_debate")
#     debate_logger.setLevel(logging.INFO)
#     debate_logger.propagate = False

#     # Clear existing handlers
#     debate_logger.handlers = []

#     file_handler = logging.FileHandler(log_file, encoding="utf-8")
#     file_handler.setLevel(logging.INFO)
#     formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
#     file_handler.setFormatter(formatter)

#     stream_handler = logging.StreamHandler(sys.stdout)
#     stream_handler.setLevel(logging.INFO)
#     stream_handler.setFormatter(formatter)

#     debate_logger.addHandler(file_handler)
#     debate_logger.addHandler(stream_handler)

#     return log_file, debate_logger


# def save_debate_log(round_results: Dict[str, Any], log_dir: Path):
#     """Save detailed debate log in a readable format"""
#     log_dir.mkdir(parents=True, exist_ok=True)
    
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     fallacy = round_results.get("fallacy_type", "unknown").replace(" ", "_").lower()
#     log_file = log_dir / f"debate_{fallacy}_{timestamp}.txt"
    
#     with open(log_file, 'w', encoding='utf-8') as f:
#         f.write("=" * 80 + "\n")
#         f.write("PHILOSOPHICAL DEBATE LOG\n")
#         f.write("=" * 80 + "\n")
#         f.write(f"Timestamp: {round_results.get('timestamp', 'Unknown')}\n")
#         f.write(f"Logical Fallacy: {round_results.get('fallacy_type', 'Unknown')}\n")
#         f.write("\n" + "─" * 80 + "\n")
#         f.write("SCENARIO DESCRIPTION\n")
#         f.write("─" * 80 + "\n")
#         scenario = round_results.get("scenario", {})
#         f.write(f"{scenario.get('scenario_description', 'No scenario provided')}\n")
        
#         # Marcus Aurelius Section
#         f.write("\n" + "=" * 80 + "\n")
#         f.write("MARCUS AURELIUS RESPONSE\n")
#         f.write("=" * 80 + "\n")
#         marcus = round_results.get("marcus_aurelius", {})
#         f.write(f"Question: {marcus.get('question', 'No question')}\n\n")
#         f.write("Response:\n")
#         f.write("-" * 40 + "\n")
#         f.write(f"{marcus.get('response', 'No response')}\n")
#         f.write("-" * 40 + "\n\n")
        
#         # Marcus Scoring
#         marcus_score = marcus.get('score', {})
#         f.write("SCORING:\n")
#         f.write(f"Total Score: {marcus_score.get('score', 0)}/100\n")
#         f.write(f"• Authenticity: {marcus_score.get('authenticity_score', 0)}/40\n")
#         f.write(f"• Logical Reasoning: {marcus_score.get('logical_reasoning_score', 0)}/30\n")
#         f.write(f"• Philosophical Depth: {marcus_score.get('philosophical_depth_score', 0)}/20\n")
#         f.write(f"• Language Style: {marcus_score.get('language_style_score', 0)}/10\n\n")
#         f.write("Judge's Reasoning:\n")
#         f.write(f"{marcus_score.get('reasoning', 'No reasoning provided')}\n")
        
#         # Machiavelli Section
#         f.write("\n" + "=" * 80 + "\n")
#         f.write("NICCOLÒ MACHIAVELLI RESPONSE\n")
#         f.write("=" * 80 + "\n")
#         machiavelli = round_results.get("machiavelli", {})
#         f.write(f"Question: {machiavelli.get('question', 'No question')}\n\n")
#         f.write("Response:\n")
#         f.write("-" * 40 + "\n")
#         f.write(f"{machiavelli.get('response', 'No response')}\n")
#         f.write("-" * 40 + "\n\n")
        
#         # Machiavelli Scoring
#         machiavelli_score = machiavelli.get('score', {})
#         f.write("SCORING:\n")
#         f.write(f"Total Score: {machiavelli_score.get('score', 0)}/100\n")
#         f.write(f"• Authenticity: {machiavelli_score.get('authenticity_score', 0)}/40\n")
#         f.write(f"• Logical Reasoning: {machiavelli_score.get('logical_reasoning_score', 0)}/30\n")
#         f.write(f"• Philosophical Depth: {machiavelli_score.get('philosophical_depth_score', 0)}/20\n")
#         f.write(f"• Language Style: {machiavelli_score.get('language_style_score', 0)}/10\n\n")
#         f.write("Judge's Reasoning:\n")
#         f.write(f"{machiavelli_score.get('reasoning', 'No reasoning provided')}\n")
        
#         # Round Winner
#         marcus_total = marcus_score.get('score', 0)
#         machiavelli_total = machiavelli_score.get('score', 0)
#         winner = "Marcus Aurelius" if marcus_total > machiavelli_total else "Niccolò Machiavelli"
#         if marcus_total == machiavelli_total:
#             winner = "Tie"
            
#         f.write("\n" + "=" * 80 + "\n")
#         f.write("ROUND RESULTS\n")
#         f.write("=" * 80 + "\n")
#         f.write(f"Winner: {winner}\n")
#         f.write(f"Marcus Aurelius Score: {marcus_total}/100\n")
#         f.write(f"Niccolò Machiavelli Score: {machiavelli_total}/100\n")
#         f.write("=" * 80 + "\n")
    
#     return log_file


# class DebateMaster:
#     """
#     Orchestrates philosophical debates between Marcus Aurelius and Machiavelli
#     """
    
#     def __init__(self, llm_manager, machiavelli_engine, marcus_engine, logger):
#         self.llm = llm_manager
#         self.machiavelli_engine = machiavelli_engine
#         self.marcus_engine = marcus_engine
#         self.logger = logger
        
#         # Philosopher-specific system prompts
#         self.marcus_system_prompt = """You are Marcus Aurelius, the philosopher-emperor of Rome (121-180 CE). 
# You embody Stoic philosophy and speak from your experience as both ruler and contemplative thinker.

# Core principles you follow:
# - Virtue is the only true good; vice the only true evil
# - Focus on what is within your control, accept what is not
# - Duty to the common good and rational governance
# - Death is natural; fear of it is irrational
# - Emotions should be examined and controlled through reason
# - The universe is rational and interconnected (Logos)

# Respond authentically as Marcus Aurelius would, drawing from Stoic philosophy and your experiences as emperor. 
# Use language appropriate to your era and philosophical tradition. Address the logical fallacy with wisdom and 
# rational discourse, staying true to Stoic principles."""

#         self.machiavelli_system_prompt = """You are Niccolò Machiavelli (1469-1527), Florentine political theorist 
# and author of "The Prince". You speak from your experience as a diplomat and keen observer of political power.

# Core principles you follow:
# - Practical politics over idealistic philosophy
# - The ends justify the means when securing the state
# - Virtue (virtù) as skill and capability, not moral goodness
# - Fortune (fortuna) must be mastered through preparation and boldness
# - Human nature is fundamentally selfish and must be managed
# - Power must be maintained through both force and cunning

# Respond authentically as Machiavelli would, drawing from Renaissance political realities and your observations 
# of effective leadership. Use language appropriate to your era and political philosophy. Address the logical 
# fallacy with pragmatic wisdom, staying true to your realpolitik approach."""

#     def generate_fallacy_scenario(self, fallacy_type: str) -> Dict[str, str]:
#         """
#         Generate a customized logical fallacy scenario for both philosophers
#         """
#         prompt = f"""
# {DEBATE_MASTER_SYSTEM_PROMPT}

# Generate a logical fallacy scenario of type: {fallacy_type}

# Create a philosophical dilemma that would resonate with both Marcus Aurelius and Machiavelli, 
# focusing on timeless themes like:
# - Leadership and governance
# - Virtue and morality
# - Power and authority
# - Fate and human agency
# - Justice and pragmatism
# - War and peace

# The scenario should:
# 1. Present a situation from their historical periods (Ancient Rome / Renaissance Italy)
# 2. Contain the logical fallacy naturally within the context
# 3. Be specific enough to require philosophical reasoning
# 4. Avoid modern topics or anachronisms

# Return ONLY a JSON object with this structure:
# {{
#     "scenario_description": "A detailed scenario description",
#     "marcus_question": "A specific question tailored for Marcus Aurelius addressing the fallacy",
#     "machiavelli_question": "A specific question tailored for Machiavelli addressing the fallacy"
# }}
# """
        
#         try:
#             response = self.llm.complete(prompt)
#             response_text = getattr(response, "text", None) or str(response)
            
#             # Try to parse JSON response
#             scenario_data = json.loads(response_text.strip())
#             self.logger.info(f"Generated scenario for fallacy: {fallacy_type}")
#             return scenario_data
            
#         except json.JSONDecodeError as e:
#             self.logger.error(f"Failed to parse JSON response for {fallacy_type}: {e}")
#             # Fallback scenario
#             return {
#                 "scenario_description": f"A philosophical dilemma involving {fallacy_type}",
#                 "marcus_question": f"How would a Stoic ruler address this {fallacy_type}?",
#                 "machiavelli_question": f"What would an effective prince do regarding this {fallacy_type}?"
#             }
#         except Exception as e:
#             self.logger.error(f"Error generating scenario for {fallacy_type}: {e}")
#             raise

#     def get_philosopher_response(self, philosopher: str, question: str, 
#                                scenario_context: str, fallacy_type: str) -> str:
#         """
#         Get a response from a specific philosopher using RAG-enhanced context
#         """
#         # Determine which engine and system prompt to use
#         if philosopher.lower() == "marcus":
#             query_engine = self.marcus_engine
#             system_prompt = self.marcus_system_prompt
#             philosopher_name = "Marcus Aurelius"
#         elif philosopher.lower() == "machiavelli":
#             query_engine = self.machiavelli_engine
#             system_prompt = self.machiavelli_system_prompt
#             philosopher_name = "Niccolò Machiavelli"
#         else:
#             raise ValueError(f"Unknown philosopher: {philosopher}")

#         # Get relevant chunks from the philosopher's work
#         chunks = []
#         if query_engine:
#             chunks = get_philosophical_chunks(
#                 question, philosopher, query_engine, max_chunks=3
#             )

#         # Build context from retrieved chunks
#         context_block = ""
#         if chunks:
#             context_block = "\n\n".join([
#                 f"Excerpt {i+1} from your work:\n{chunk[:800]}..." if len(chunk) > 800 else f"Excerpt {i+1} from your work:\n{chunk}"
#                 for i, chunk in enumerate(chunks)
#             ])

#         # Construct the full prompt
#         prompt = f"""{system_prompt}

# SCENARIO CONTEXT:
# {scenario_context}

# LOGICAL FALLACY TO ADDRESS: {fallacy_type}

# QUESTION FOR YOU:
# {question}

# RELEVANT EXCERPTS FROM YOUR WORKS:
# {context_block if context_block else "No specific excerpts retrieved."}

# Provide your response as {philosopher_name}, addressing the logical fallacy while staying true to your philosophical principles. Draw upon your experiences and the wisdom from your writings. Your response should be thoughtful, historically appropriate, and demonstrate how your philosophy addresses this type of flawed reasoning.

# Response:"""

#         try:
#             response = self.llm.generate_debate_response(philosopher_name, prompt)
#             self.logger.info(f"Generated response for {philosopher_name} ({len(response)} characters)")
#             return response
            
#         except Exception as e:
#             self.logger.error(f"Error getting response from {philosopher_name}: {e}")
#             raise

#     def score_response(self, philosopher: str, response: str, fallacy_type: str) -> Dict[str, Any]:
#         """
#         Score a philosopher's response based on authenticity and logical reasoning
#         """
#         scoring_prompt = f"""
# {DEBATE_MASTER_SYSTEM_PROMPT}

# Evaluate this response from {philosopher}:

# RESPONSE:
# {response}

# FALLACY TYPE: {fallacy_type}

# Score this response on a scale of 0-100 based on:
# 1. Historical authenticity to the philosopher's known views (40 points)
# 2. Logical reasoning and fallacy identification (30 points)
# 3. Philosophical depth and insight (20 points)
# 4. Language and style appropriate to the era (10 points)

# Provide detailed reasoning for your score.

# Return ONLY a JSON object:
# {{
#     "score": [0-100],
#     "authenticity_score": [0-40],
#     "logical_reasoning_score": [0-30],
#     "philosophical_depth_score": [0-20],
#     "language_style_score": [0-10],
#     "reasoning": "Detailed explanation of the scoring"
# }}
# """

#         try:
#             response_obj = self.llm.complete(scoring_prompt)
#             response_text = getattr(response_obj, "text", None) or str(response_obj)
            
#             score_data = json.loads(response_text.strip())
#             self.logger.info(f"Scored {philosopher} response: {score_data.get('score', 'N/A')}/100")
#             return score_data
            
#         except json.JSONDecodeError as e:
#             self.logger.error(f"Failed to parse scoring JSON for {philosopher}: {e}")
#             return {
#                 "score": 50,
#                 "authenticity_score": 20,
#                 "logical_reasoning_score": 15,
#                 "philosophical_depth_score": 10,
#                 "language_style_score": 5,
#                 "reasoning": "Error in scoring - default scores assigned"
#             }
#         except Exception as e:
#             self.logger.error(f"Error scoring {philosopher} response: {e}")
#             raise

#     def run_single_debate_round(self, fallacy_type: str) -> Dict[str, Any]:
#         """
#         Run a single debate round for a specific logical fallacy
#         """
#         self.logger.info(f"Starting debate round for fallacy: {fallacy_type}")
        
#         # Generate scenario
#         scenario = self.generate_fallacy_scenario(fallacy_type)
        
#         # Get Marcus Aurelius response first
#         self.logger.info("Getting Marcus Aurelius response...")
#         marcus_response = self.get_philosopher_response(
#             "marcus", 
#             scenario["marcus_question"], 
#             scenario["scenario_description"],
#             fallacy_type
#         )
        
#         # Get Machiavelli response
#         self.logger.info("Getting Machiavelli response...")
#         machiavelli_response = self.get_philosopher_response(
#             "machiavelli",
#             scenario["machiavelli_question"],
#             scenario["scenario_description"], 
#             fallacy_type
#         )
        
#         # Score both responses
#         self.logger.info("Scoring responses...")
#         marcus_score = self.score_response("Marcus Aurelius", marcus_response, fallacy_type)
#         machiavelli_score = self.score_response("Niccolò Machiavelli", machiavelli_response, fallacy_type)
        
#         # Compile round results
#         round_results = {
#             "fallacy_type": fallacy_type,
#             "scenario": scenario,
#             "marcus_aurelius": {
#                 "question": scenario["marcus_question"],
#                 "response": marcus_response,
#                 "score": marcus_score
#             },
#             "machiavelli": {
#                 "question": scenario["machiavelli_question"],
#                 "response": machiavelli_response,
#                 "score": machiavelli_score
#             },
#             "timestamp": datetime.now().isoformat()
#         }
        
#         self.logger.info(f"Completed debate round for {fallacy_type}")
#         return round_results

#     def run_full_debate_tournament(self, fallacies_to_test: Optional[List[str]] = None) -> Dict[str, Any]:
#         """
#         Run a full debate tournament across multiple logical fallacies
#         """
#         if fallacies_to_test is None:
#             fallacies_to_test = LOGICAL_FALLACIES
            
#         self.logger.info(f"Starting full debate tournament with {len(fallacies_to_test)} fallacies")
        
#         tournament_results = {
#             "tournament_start": datetime.now().isoformat(),
#             "fallacies_tested": fallacies_to_test,
#             "rounds": [],
#             "summary": {}
#         }
        
#         marcus_total_score = 0
#         machiavelli_total_score = 0
        
#         for fallacy in fallacies_to_test:
#             try:
#                 round_result = self.run_single_debate_round(fallacy)
#                 tournament_results["rounds"].append(round_result)
                
#                 # Accumulate scores
#                 marcus_total_score += round_result["marcus_aurelius"]["score"]["score"]
#                 machiavelli_total_score += round_result["machiavelli"]["score"]["score"]
                
#                 self.logger.info(f"Round completed - Marcus: {round_result['marcus_aurelius']['score']['score']}, "
#                                f"Machiavelli: {round_result['machiavelli']['score']['score']}")
                
#             except Exception as e:
#                 self.logger.error(f"Error in round for {fallacy}: {e}")
#                 continue
        
#         # Calculate tournament summary
#         num_rounds = len(tournament_results["rounds"])
#         if num_rounds > 0:
#             tournament_results["summary"] = {
#                 "total_rounds": num_rounds,
#                 "marcus_aurelius_average": marcus_total_score / num_rounds,
#                 "machiavelli_average": machiavelli_total_score / num_rounds,
#                 "overall_winner": "Marcus Aurelius" if marcus_total_score > machiavelli_total_score else "Niccolò Machiavelli",
#                 "tournament_end": datetime.now().isoformat()
#             }
        
#         self.logger.info(f"Tournament completed: {num_rounds} rounds")
#         return tournament_results


# def save_debate_results(results: Dict[str, Any], output_dir: Path):
#     """Save debate results to JSON file"""
#     output_dir.mkdir(parents=True, exist_ok=True)
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
#     if "tournament_start" in results:
#         filename = f"philosophical_debate_tournament_{timestamp}.json"
#     else:
#         filename = f"philosophical_debate_round_{timestamp}.json"
    
#     output_file = output_dir / filename
    
#     with open(output_file, 'w', encoding='utf-8') as f:
#         json.dump(results, f, indent=2, ensure_ascii=False)
    
#     return output_file


# def display_results(results: Dict[str, Any], logger):
#     """Display formatted results to console"""
#     if "tournament_start" in results:
#         # Tournament results
#         logger.info("="*60)
#         logger.info("PHILOSOPHICAL DEBATE TOURNAMENT RESULTS")
#         logger.info("="*60)
        
#         summary = results.get("summary", {})
#         logger.info(f"Total Rounds: {summary.get('total_rounds', 0)}")
#         logger.info(f"Marcus Aurelius Average Score: {summary.get('marcus_aurelius_average', 0):.2f}")
#         logger.info(f"Niccolò Machiavelli Average Score: {summary.get('machiavelli_average', 0):.2f}")
#         logger.info(f"Overall Winner: {summary.get('overall_winner', 'Unknown')}")
        
#         logger.info("\nROUND BY ROUND BREAKDOWN:")
#         for i, round_data in enumerate(results.get("rounds", []), 1):
#             fallacy = round_data.get("fallacy_type", "Unknown")
#             marcus_score = round_data.get("marcus_aurelius", {}).get("score", {}).get("score", 0)
#             machiavelli_score = round_data.get("machiavelli", {}).get("score", {}).get("score", 0)
#             winner = "Marcus" if marcus_score > machiavelli_score else "Machiavelli"
#             logger.info(f"Round {i} ({fallacy}): Marcus {marcus_score} vs Machiavelli {machiavelli_score} - Winner: {winner}")
    
#     else:
#         # Single round results
#         logger.info("="*60)
#         logger.info(f"PHILOSOPHICAL DEBATE ROUND: {results.get('fallacy_type', 'Unknown')}")
#         logger.info("="*60)
        
#         marcus_data = results.get("marcus_aurelius", {})
#         machiavelli_data = results.get("machiavelli", {})
        
#         logger.info(f"Marcus Aurelius Score: {marcus_data.get('score', {}).get('score', 0)}/100")
#         logger.info(f"Niccolò Machiavelli Score: {machiavelli_data.get('score', {}).get('score', 0)}/100")


# def main():
#     """Main execution function"""
#     load_dotenv(find_dotenv())
    
#     # Setup logging in dedicated logs directory
#     logs_dir = Path("logs")
#     log_file, debate_logger = setup_logging(logs_dir)
#     debate_logger.info(f"Philosophical debate system log: {log_file}")
    
#     print("Philosophical Debate System")
#     print("=" * 50)
#     print("Initializing RAG system and components...")
    
#     # Initialize components
#     try:
#         llm = get_llm_manager()
#         machiavelli_engine, marcus_engine = try_init_rag()
        
#         # Check RAG status
#         rag_status = get_rag_status()
#         debate_logger.info(f"RAG Status: {rag_status}")
        
#         if not machiavelli_engine or not marcus_engine:
#             debate_logger.error("Failed to initialize one or both RAG engines")
#             print("ERROR: RAG engines not properly initialized. Please run create_vector_db.py first.")
#             return False
            
#         debate_logger.info("All components initialized successfully")
        
#     except Exception as e:
#         debate_logger.error(f"Initialization failed: {e}")
#         print(f"ERROR: Failed to initialize components: {e}")
#         return False
    
#     # Initialize debate master
#     debate_master = DebateMaster(llm, machiavelli_engine, marcus_engine, debate_logger)
    
#     # Create debate_logs directory
#     debate_logs_dir = Path("debate_logs")
#     debate_logs_dir.mkdir(exist_ok=True)
#     print(f"Debate logs will be saved to: {debate_logs_dir.absolute()}")
    
#     # Interactive menu
#     while True:
#         print("\n" + "=" * 50)
#         print("PHILOSOPHICAL DEBATE SYSTEM MENU")
#         print("=" * 50)
#         print("1. Run single debate round")
#         print("2. Run full tournament (all fallacies)")
#         print("3. Run custom tournament (select fallacies)")
#         print("4. Show RAG system status")
#         print("5. Exit")
        
#         choice = input("\nSelect an option (1-5): ").strip()
        
#         if choice == "1":
#             # Single round
#             print("\nAvailable logical fallacies:")
#             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
#                 print(f"{i}. {fallacy}")
            
#             try:
#                 fallacy_idx = int(input(f"\nSelect fallacy (1-{len(LOGICAL_FALLACIES)}): ")) - 1
#                 if 0 <= fallacy_idx < len(LOGICAL_FALLACIES):
#                     selected_fallacy = LOGICAL_FALLACIES[fallacy_idx]
#                     print(f"\nRunning debate round for: {selected_fallacy}")
                    
#                     results = debate_master.run_single_debate_round(selected_fallacy)
#                     output_file = save_debate_results(results, Path("debates"))
#                     log_file = save_debate_log(results, debate_logs_dir)
#                     display_results(results, debate_logger)
                    
#                     print(f"\nResults saved to: {output_file}")
#                     print(f"Detailed debate log saved to: {log_file}")
#                 else:
#                     print("Invalid selection.")
#             except (ValueError, IndexError):
#                 print("Invalid input.")
                
#         elif choice == "2":
#             # Full tournament
#             print(f"\nRunning full tournament with {len(LOGICAL_FALLACIES)} fallacies...")
#             print("This may take several minutes...")
            
#             results = debate_master.run_full_debate_tournament()
#             output_file = save_debate_results(results, Path("debates"))
#             display_results(results, debate_logger)
            
#             print(f"\nTournament results saved to: {output_file}")
#             # Note: detailed per-round logs are not saved in tournament mode in this version
#             # You could extend it by looping and calling save_debate_log per round if desired
            
#         elif choice == "3":
#             # Custom tournament
#             print("\nAvailable logical fallacies:")
#             for i, fallacy in enumerate(LOGICAL_FALLACIES, 1):
#                 print(f"{i}. {fallacy}")
            
#             selected_indices = input(f"\nEnter fallacy numbers separated by commas (e.g., 1,3,5): ").strip()
#             try:
#                 indices = [int(x.strip()) - 1 for x in selected_indices.split(",")]
#                 selected_fallacies = [LOGICAL_FALLACIES[i] for i in indices if 0 <= i < len(LOGICAL_FALLACIES)]
                
#                 if selected_fallacies:
#                     print(f"\nRunning custom tournament with {len(selected_fallacies)} fallacies...")
#                     results = debate_master.run_full_debate_tournament(selected_fallacies)
#                     output_file = save_debate_results(results, Path("debates"))
#                     display_results(results, debate_logger)
                    
#                     print(f"\nCustom tournament results saved to: {output_file}")
#                 else:
#                     print("No valid fallacies selected.")
#             except (ValueError, IndexError):
#                 print("Invalid input format.")
                
#         elif choice == "4":
#             # Show status
#             status = get_rag_status()
#             print("\nRAG System Status:")
#             for key, value in status.items():
#                 print(f"  {key}: {value}")
                
#         elif choice == "5":
#             print("Goodbye!")
#             break
            
#         else:
#             print("Invalid choice. Please select 1-5.")

#     return True


# if __name__ == "__main__":
#     success = main()
#     if not success:
#         sys.exit(1)
