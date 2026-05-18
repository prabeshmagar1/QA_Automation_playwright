# importing the logger module for the record testing log
import logging
# handling the operating system operations
import os


def get_logger(test_name):
    # Create logs folder if not exists
    # parent_dir = os.path.dirname(os.getcwd())
    #parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__))

    current_dir = os.path.dirname(os.path.abspath(__file__))
    print("currrent",current_dir)
    project_root = os.path.dirname(current_dir)
    print("Project",project_root)
    log_dir = os.path.join(project_root, "logs")

    print("log",log_dir)

    # Create logs folder in parent directory
    # log_dir = os.path.join(parent_dir, "logs")
    os.makedirs(log_dir, exist_ok=True)

    # Create log file name based on test file
    log_file = os.path.join(log_dir, f"{test_name}.log")

    logger = logging.getLogger(test_name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file, 'w')
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger, log_dir

if __name__ == "__main__":
    logger = get_logger("test_sample")
    logger.info("Logger test working")