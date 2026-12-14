import unittest

from app.services.approval_policy import (
    ApprovalStatus,
    can_publish,
)


class ApprovalPolicyTests(unittest.TestCase):

    def test_approved_content_can_publish(self):
        self.assertTrue(
            can_publish(ApprovalStatus.APPROVED)
        )

    def test_pending_content_cannot_publish(self):
        self.assertFalse(
            can_publish(ApprovalStatus.PENDING)
        )

    def test_rejected_content_cannot_publish(self):
        self.assertFalse(
            can_publish(ApprovalStatus.REJECTED)
        )

    def test_revision_content_cannot_publish(self):
        self.assertFalse(
            can_publish(ApprovalStatus.REVISION_REQUIRED)
        )


if __name__ == "__main__":
    unittest.main()
