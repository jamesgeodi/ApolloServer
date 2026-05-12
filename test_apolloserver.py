# test_apolloserver.py
"""
Tests for ApolloServer module.
"""

import unittest
from apolloserver import ApolloServer

class TestApolloServer(unittest.TestCase):
    """Test cases for ApolloServer class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ApolloServer()
        self.assertIsInstance(instance, ApolloServer)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ApolloServer()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
