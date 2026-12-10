# The anonymous version count (put.gd-desktop: Settings → General → Updates → Version count).
# The app POSTs its version and five booleans to https://app.put.gd/api/v1/version-count once a
# day; app.put.gd/versions GETs the totals. The path is CloudFront -> Lambda function URL (through
# origin access control) -> DynamoDB counters.
#
# No IP address is kept anywhere on that path, and tools/test_version_count.py fails CI if that
# changes:
# - the app.put.gd distribution has no standard log (logging_config, or a v2 log delivery), no
#   real-time log config and no WAF;
# - there is no API Gateway or load balancer; function URLs have no access logs;
# - the function's role has no CloudWatch Logs permission and there is no log group, so nothing
#   the runtime or the code writes is stored;
# - the cache behavior forwards no viewer cookie or query string and one viewer header, the body's
#   SHA-256 that origin access control needs to sign a POST; the function reads only the method and
#   the body.

resource "aws_dynamodb_table" "version_counts" {
  name         = "putgd-version-counts"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "pk"
  range_key    = "sk"

  # pk: D#<UTC day>, W#<ISO week> or M#<month>; sk: the version (days) or the channel.
  attribute {
    name = "pk"
    type = "S"
  }

  attribute {
    name = "sk"
    type = "S"
  }

  # Days go after 90 days, weeks and months after 400.
  ttl {
    attribute_name = "expires"
    enabled        = true
  }
}

data "aws_iam_policy_document" "version_count_trust" {
  statement {
    actions = ["sts:AssumeRole"]

    principals {
      type        = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "version_count" {
  name               = "putgd-version-count"
  description        = "The version count function: its counters table only, and no logs"
  assume_role_policy = data.aws_iam_policy_document.version_count_trust.json
}

# Deliberately no logs:CreateLogGroup, logs:CreateLogStream or logs:PutLogEvents.
data "aws_iam_policy_document" "version_count" {
  statement {
    sid       = "Counters"
    actions   = ["dynamodb:UpdateItem", "dynamodb:Query"]
    resources = [aws_dynamodb_table.version_counts.arn]
  }
}

resource "aws_iam_role_policy" "version_count" {
  name   = "counters-only"
  role   = aws_iam_role.version_count.id
  policy = data.aws_iam_policy_document.version_count.json
}

data "archive_file" "version_count" {
  type        = "zip"
  source_file = "${path.module}/../api/version_count.py"
  output_path = "${path.module}/.build/version_count.zip"
}

resource "aws_lambda_function" "version_count" {
  function_name    = "putgd-version-count"
  description      = "app.put.gd/api/v1/version-count: anonymous version counters"
  role             = aws_iam_role.version_count.arn
  runtime          = "python3.13"
  handler          = "version_count.handler"
  filename         = data.archive_file.version_count.output_path
  source_code_hash = data.archive_file.version_count.output_base64sha256
  memory_size      = 128
  timeout          = 10
  # Caps cost and abuse; a ping throttled by it is lost, and the app tries again within the hour.
  reserved_concurrent_executions = 2
}

# Only CloudFront can call it: IAM auth, signed by the distribution's origin access control.
resource "aws_lambda_function_url" "version_count" {
  function_name      = aws_lambda_function.version_count.function_name
  authorization_type = "AWS_IAM"
}

resource "aws_lambda_permission" "version_count_url" {
  statement_id  = "CloudFrontInvokeFunctionUrl"
  action        = "lambda:InvokeFunctionUrl"
  function_name = aws_lambda_function.version_count.function_name
  principal     = "cloudfront.amazonaws.com"
  source_arn    = aws_cloudfront_distribution.site.arn
}

resource "aws_lambda_permission" "version_count_invoke" {
  statement_id  = "CloudFrontInvokeFunction"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.version_count.function_name
  principal     = "cloudfront.amazonaws.com"
  source_arn    = aws_cloudfront_distribution.site.arn
}

resource "aws_cloudfront_origin_access_control" "version_count" {
  name                              = "putgd-version-count"
  description                       = "app.put.gd/api/v1/* to the version count function URL"
  origin_access_control_origin_type = "lambda"
  signing_behavior                  = "always"
  signing_protocol                  = "sigv4"
}

# GET (the page's totals) cached five minutes; POST is never cached. No header, cookie or query
# string is in the key, and with no origin request policy none is forwarded either.
resource "aws_cloudfront_cache_policy" "version_count" {
  name        = "putgd-version-count"
  comment     = "Version count totals: 5 minutes, nothing from the viewer"
  min_ttl     = 0
  default_ttl = 300
  max_ttl     = 300

  parameters_in_cache_key_and_forwarded_to_origin {
    enable_accept_encoding_gzip   = false
    enable_accept_encoding_brotli = false

    cookies_config {
      cookie_behavior = "none"
    }

    headers_config {
      header_behavior = "none"
    }

    query_strings_config {
      query_string_behavior = "none"
    }
  }
}

# Origin access control signs a POST to a function URL with the body's SHA-256, which the app
# sends as x-amz-content-sha256. That header, derived from the body, is the only one forwarded.
resource "aws_cloudfront_origin_request_policy" "version_count" {
  name    = "putgd-version-count"
  comment = "Version count: only the body's SHA-256 for origin access control"

  cookies_config {
    cookie_behavior = "none"
  }

  headers_config {
    header_behavior = "whitelist"
    headers {
      items = ["x-amz-content-sha256"]
    }
  }

  query_strings_config {
    query_string_behavior = "none"
  }
}

output "version_count_function_url" {
  description = "The function URL CloudFront calls; it refuses unsigned requests."
  value       = aws_lambda_function_url.version_count.function_url
}
