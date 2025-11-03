#!/usr/bin/env python
"""
main.py
-------
This file serves as the entry point for running the BlogAgentBoiler framework.
It provides several commands to manage agents, execute tasks, and control workflows.

Ensure that your environment variables (API keys, model names, etc.) are set in the .env file.
"""

import sys
import os
import structlog
from crew_ai.config import Config, setup_logging
from crew_ai.crew import BlogagentCrew

# Initialize logging before anything else
setup_logging()
logger = structlog.get_logger(__name__)


def _initialize():
    """
    Initialize the application by validating environment variables.
    """
    try:
        Config.validate()
        provider = Config.get_model_provider()
        model_name = Config.get_model_name()
        logger.info(
            "application_initialized",
            provider=provider,
            model=model_name
        )
    except ValueError as e:
        logger.error("initialization_failed", error=str(e))
        sys.exit(1)
    except Exception as e:
        logger.error("unexpected_initialization_error", error=str(e), exc_info=True)
        sys.exit(1)


def run():
    """
    Run the crew with default inputs.
    """
    _initialize()
    
    logger.info("starting_crew_execution")
    inputs = {
        "url": "https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/l"
    }
    
    try:
        result = BlogagentCrew().crew().kickoff(inputs=inputs)
        logger.info("crew_execution_completed", status="success")
        return result
    except Exception as e:
        logger.error("crew_execution_failed", error=str(e), exc_info=True)
        raise


def train():
    """
    Train the crew for a given number of iterations.
    
    Usage:
        train <iterations> <filename>
    """
    _initialize()
    
    # sys.argv[0] is script name, sys.argv[1] is command, so args start at sys.argv[2]
    if len(sys.argv) < 4:
        logger.error("insufficient_arguments", required=4, provided=len(sys.argv))
        raise ValueError("Usage: train <iterations> <filename>")
    
    try:
        n_iterations = int(sys.argv[2])
        filename = sys.argv[3]
    except ValueError as e:
        logger.error("invalid_argument_type", error=str(e))
        raise ValueError(f"Invalid arguments: iterations must be an integer. Error: {e}")
    
    logger.info("starting_crew_training", iterations=n_iterations, filename=filename)
    inputs = {
        "url": "https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/"
    }
    
    try:
        result = BlogagentCrew().crew().train(
            n_iterations=n_iterations, 
            filename=filename, 
            inputs=inputs
        )
        logger.info("crew_training_completed", status="success")
        return result
    except Exception as e:
        logger.error("crew_training_failed", error=str(e), iterations=n_iterations, exc_info=True)
        raise


def replay():
    """
    Replay the crew execution from a specific task.
    
    Usage:
        replay <task_id>
    """
    _initialize()
    
    # sys.argv[0] is script name, sys.argv[1] is command, so task_id is sys.argv[2]
    if len(sys.argv) < 3:
        logger.error("insufficient_arguments", required=3, provided=len(sys.argv))
        raise ValueError("Usage: replay <task_id>")
    
    task_id = sys.argv[2]
    logger.info("starting_crew_replay", task_id=task_id)
    
    try:
        result = BlogagentCrew().crew().replay(task_id=task_id)
        logger.info("crew_replay_completed", status="success", task_id=task_id)
        return result
    except Exception as e:
        logger.error("crew_replay_failed", error=str(e), task_id=task_id, exc_info=True)
        raise


def test():
    """
    Test the crew execution and returns the results.
    
    Usage:
        test <iterations> <model_name>
    """
    _initialize()
    
    # sys.argv[0] is script name, sys.argv[1] is command, so args start at sys.argv[2]
    if len(sys.argv) < 4:
        logger.error("insufficient_arguments", required=4, provided=len(sys.argv))
        raise ValueError("Usage: test <iterations> <model_name>")
    
    try:
        n_iterations = int(sys.argv[2])
        model_name = sys.argv[3]
    except ValueError as e:
        logger.error("invalid_argument_type", error=str(e))
        raise ValueError(f"Invalid arguments: iterations must be an integer. Error: {e}")
    
    provider = Config.get_model_provider()
    logger.info(
        "starting_crew_test",
        iterations=n_iterations,
        provider=provider,
        model=model_name
    )
    inputs = {
        "url": "https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/"
    }
    
    try:
        # Note: The test method may need to be updated in CrewAI to support
        # different providers. For now, we pass the model name.
        # This is a CrewAI framework limitation, not our code.
        result = BlogagentCrew().crew().test(
            n_iterations=n_iterations, 
            openai_model_name=model_name,  # Legacy parameter name
            inputs=inputs
        )
        logger.info("crew_test_completed", status="success")
        return result
    except Exception as e:
        logger.error(
            "crew_test_failed",
            error=str(e),
            iterations=n_iterations,
            provider=provider,
            model=model_name,
            exc_info=True
        )
        raise


def main():
    """
    Main entry point for the CLI application.
    """
    if len(sys.argv) < 2:
        logger.info("no_command_provided", defaulting_to="run")
        run()
    else:
        command = sys.argv[1].lower()
        if command == "run":
            run()
        elif command == "train":
            train()
        elif command == "replay":
            replay()
        elif command == "test":
            test()
        else:
            logger.error("unknown_command", command=command)
            print(f"Unknown command: {command}")
            print("Available commands: run, train, replay, test")
            sys.exit(1)


if __name__ == "__main__":
    main()
