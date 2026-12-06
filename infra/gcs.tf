# gcs.put.gd: HTTPS front for the public Google Cloud Storage bucket of the same name.
# GCS's direct CNAME endpoint (c.storage.googleapis.com) only serves plain HTTP, so CloudFront
# terminates TLS with a us-east-1 ACM certificate and fetches objects over HTTPS from
# https://storage.googleapis.com/<bucket>/<key>.

resource "aws_acm_certificate" "gcs" {
  provider          = aws.us_east_1
  domain_name       = var.gcs_domain
  validation_method = "DNS"
  key_algorithm     = "EC_prime256v1"

  lifecycle {
    create_before_destroy = true
  }
}

resource "aws_route53_record" "gcs_validation" {
  for_each = {
    for option in aws_acm_certificate.gcs.domain_validation_options : option.domain_name => {
      name   = option.resource_record_name
      type   = option.resource_record_type
      record = option.resource_record_value
    }
  }

  zone_id = data.aws_route53_zone.zone.zone_id
  name    = each.value.name
  type    = each.value.type
  ttl     = 300
  records = [each.value.record]
}

resource "aws_acm_certificate_validation" "gcs" {
  provider                = aws.us_east_1
  certificate_arn         = aws_acm_certificate.gcs.arn
  validation_record_fqdns = [for record in aws_route53_record.gcs_validation : record.fqdn]
}

resource "aws_cloudfront_distribution" "gcs" {
  enabled         = true
  comment         = "gcs.put.gd Google Cloud Storage public bucket"
  aliases         = [var.gcs_domain]
  http_version    = "http2and3"
  is_ipv6_enabled = true
  price_class     = "PriceClass_100"

  origin {
    origin_id   = "gcs"
    domain_name = "storage.googleapis.com"
    origin_path = "/${var.gcs_bucket_name}"

    custom_origin_config {
      http_port              = 80
      https_port             = 443
      origin_protocol_policy = "https-only"
      origin_ssl_protocols   = ["TLSv1.2"]
    }
  }

  default_cache_behavior {
    target_origin_id           = "gcs"
    viewer_protocol_policy     = "redirect-to-https"
    allowed_methods            = ["GET", "HEAD"]
    cached_methods             = ["GET", "HEAD"]
    compress                   = true
    cache_policy_id            = data.aws_cloudfront_cache_policy.caching_optimized.id
    response_headers_policy_id = data.aws_cloudfront_response_headers_policy.security_headers.id
  }

  restrictions {
    geo_restriction {
      restriction_type = "none"
    }
  }

  viewer_certificate {
    acm_certificate_arn      = aws_acm_certificate_validation.gcs.certificate_arn
    ssl_support_method       = "sni-only"
    minimum_protocol_version = "TLSv1.2_2021"
  }
}

resource "aws_route53_record" "gcs" {
  for_each = toset(["A", "AAAA"])

  zone_id = data.aws_route53_zone.zone.zone_id
  name    = var.gcs_domain
  type    = each.key

  alias {
    name                   = aws_cloudfront_distribution.gcs.domain_name
    zone_id                = aws_cloudfront_distribution.gcs.hosted_zone_id
    evaluate_target_health = false
  }
}
