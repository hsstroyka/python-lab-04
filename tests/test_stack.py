import unittest

from src.stack import Stack


class TestStack(unittest.TestCase):

    def test_lifo_invariant(self) -> None:
        stack = Stack()
        for item in (1, 2, 3):
            stack.push(item)
            self.assertEqual(stack.peek(), item)

        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.peek(), 2)
        stack.push(4)
        self.assertEqual([stack.pop(), stack.pop(), stack.pop()], [4, 2, 1])

    def test_length_and_bool(self) -> None:
        stack = Stack()
        self.assertEqual(len(stack), 0)
        self.assertFalse(stack)
        stack.push(0)
        self.assertEqual(len(stack), 1)
        self.assertTrue(stack)
        stack.pop()
        self.assertEqual(len(stack), 0)
        self.assertFalse(stack)

    def test_peek_does_not_remove_item(self) -> None:
        stack = Stack()
        stack.push("hello")
        self.assertEqual(stack.peek(), "hello")
        self.assertEqual(len(stack), 1)
        self.assertEqual(stack.pop(), "hello")

    def test_empty_stack(self) -> None:
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.peek()
        with self.assertRaises(IndexError):
            stack.pop()
