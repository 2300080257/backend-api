"""
Run all tests for the AR Furniture application
"""

import unittest
import sys
from pathlib import Path
import logging

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('test.log'),
            logging.StreamHandler()
        ]
    )

def run_tests():
    """Run all tests in the tests directory"""
    # Set up logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    # Find all test files
    test_dir = Path(__file__).parent / 'app' / 'tests'
    test_files = test_dir.glob('test_*.py')
    
    # Create test suite
    suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    
    # Add all tests to suite
    for test_file in test_files:
        module_name = f"app.tests.{test_file.stem}"
        try:
            tests = loader.loadTestsFromName(module_name)
            suite.addTests(tests)
        except Exception as e:
            logger.error(f"Error loading tests from {module_name}: {e}")
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return appropriate exit code
    return 0 if result.wasSuccessful() else 1

if __name__ == '__main__':
    sys.exit(run_tests())