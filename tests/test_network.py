import unittest
from unittest.mock import Mock

from piazza_api.network import Network


class InstructorAnswerTest(unittest.TestCase):
    def test_answer_accepts_documented_post_id_forms(self):
        network = Network("test-network", Mock())
        response = {"id": "answer-1"}
        network._rpc = Mock()
        network._rpc.content_instructor_answer.return_value = response

        for post, cid in [("post-1", "post-1"), (42, 42), ({"id": "post-1"}, "post-1")]:
            with self.subTest(post=post):
                result = network.create_instructor_answer(post, "answer", 1, anonymous=True)

                self.assertIs(result, response)
                network._rpc.content_instructor_answer.assert_called_with({
                    "cid": cid,
                    "type": "i_answer",
                    "content": "answer",
                    "revision": 1,
                    "anonymous": "yes",
                })


class PostIdFormsTest(unittest.TestCase):
    """Methods documented as taking a post dict, or its ID directly."""

    # (method, extra arguments, RPC method that should receive the ID)
    METHODS = [
        ("create_followup", ("content",), "content_create"),
        ("create_reply", ("content",), "content_create"),
        ("update_post", ("content",), "content_update"),
        ("resolve_post", (), "content_mark_resolved"),
        ("pin_post", (), "content_pin"),
    ]

    def test_accepts_documented_post_id_forms(self):
        for method, args, rpc_method in self.METHODS:
            for post, cid in [("post-1", "post-1"), (42, 42), ({"id": "post-1"}, "post-1")]:
                with self.subTest(method=method, post=post):
                    network = Network("test-network", Mock())
                    network._rpc = Mock()

                    getattr(network, method)(post, *args)

                    rpc = getattr(network._rpc, rpc_method)
                    rpc.assert_called_once()
                    self.assertEqual(rpc.call_args[0][0]["cid"], cid)
