data "aws_route53_zone" "zone" {
  name = var.zone_name
}

resource "aws_route53_record" "apex_txt" {
  zone_id = data.aws_route53_zone.zone.zone_id
  name    = trimsuffix(var.zone_name, ".")
  type    = "TXT"
  ttl     = 300
  records = [
    "google-site-verification=wNzpp8a-vopjYawJsTXo9FAtk3hXCimACOXBpK6J-Kw",
    "purelymail_ownership_proof=6bf2f8d8286b3ec2642adbb7f56f4ae44fbef22fe66b7dd9b06f0ce27dcf6e8a063c788912d52d8864004b99e11ee698fad93ce162017ac0970af62863b29cea",
    "v=spf1 include:_spf.purelymail.com ~all",
  ]
}

resource "aws_route53_record" "purelymail_mx" {
  zone_id = data.aws_route53_zone.zone.zone_id
  name    = trimsuffix(var.zone_name, ".")
  type    = "MX"
  ttl     = 300
  records = ["50 mailserver.purelymail.com."]
}

resource "aws_route53_record" "purelymail_cname" {
  for_each = {
    "purelymail1._domainkey" = "key1.dkimroot.purelymail.com."
    "purelymail2._domainkey" = "key2.dkimroot.purelymail.com."
    "purelymail3._domainkey" = "key3.dkimroot.purelymail.com."
    "_dmarc"                 = "dmarcroot.purelymail.com."
    "autoconfig"             = "autoconfig.purelymail.com."
  }

  zone_id = data.aws_route53_zone.zone.zone_id
  name    = "${each.key}.${trimsuffix(var.zone_name, ".")}"
  type    = "CNAME"
  ttl     = 300
  records = [each.value]
}

resource "aws_route53_record" "purelymail_autodiscover" {
  zone_id = data.aws_route53_zone.zone.zone_id
  name    = "_autodiscover._tcp.${trimsuffix(var.zone_name, ".")}"
  type    = "SRV"
  ttl     = 300
  records = ["0 0 443 autodiscover.purelymail.com."]
}

resource "aws_route53_record" "pages" {
  for_each = {
    admin = "putgd-admin.pages.dev"
    api   = "putgd-api.pages.dev"
    share = "putgd-share.pages.dev"
  }

  zone_id = data.aws_route53_zone.zone.zone_id
  name    = "${each.key}.${trimsuffix(var.zone_name, ".")}"
  type    = "CNAME"
  ttl     = 300
  records = [each.value]
}

resource "aws_acm_certificate" "site" {
  provider          = aws.us_east_1
  domain_name       = var.domain
  validation_method = "DNS"
  key_algorithm     = "EC_prime256v1"

  lifecycle {
    create_before_destroy = true
  }
}

resource "aws_route53_record" "validation" {
  for_each = {
    for option in aws_acm_certificate.site.domain_validation_options : option.domain_name => {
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

resource "aws_acm_certificate_validation" "site" {
  provider                = aws.us_east_1
  certificate_arn         = aws_acm_certificate.site.arn
  validation_record_fqdns = [for record in aws_route53_record.validation : record.fqdn]
}

resource "aws_route53_record" "site" {
  for_each = toset(["A", "AAAA"])

  zone_id = data.aws_route53_zone.zone.zone_id
  name    = var.domain
  type    = each.key

  alias {
    name                   = aws_cloudfront_distribution.site.domain_name
    zone_id                = aws_cloudfront_distribution.site.hosted_zone_id
    evaluate_target_health = false
  }
}
