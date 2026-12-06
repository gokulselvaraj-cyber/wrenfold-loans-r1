variable "branch" {
  type = string
}

resource "aws_sqs_queue" "overdue_notices" {
  name                      = "${var.branch}-overdue-notices"
  message_retention_seconds = 345600
}
