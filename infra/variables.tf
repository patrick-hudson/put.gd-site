variable "region" {
  description = "Region for the site bucket. The uploads bucket is in us-east-2, so the site bucket is too."
  type        = string
  default     = "us-east-2"
}

variable "domain" {
  description = "Host name the landing page is served on."
  type        = string
  default     = "app.put.gd"
}

variable "zone_name" {
  description = "Existing Route 53 hosted zone that holds the domain."
  type        = string
  default     = "put.gd."
}

variable "bucket_name" {
  description = "Private bucket that holds the site files; only CloudFront reads it."
  type        = string
  default     = "putgd-site"
}

variable "github_repository_name" {
  description = "Name of the GitHub repository allowed to assume the deploy role through OIDC."
  type        = string
  default     = "put.gd-site"
}

# The repository uses GitHub's immutable OIDC subject, so the token's "sub" carries the owner and
# repository ids: repo:OWNER@OWNER_ID/REPO@REPO_ID:environment:NAME. The repository moves from
# patrick-hudson to the putgd organization (put.gd-desktop #2554). A transfer keeps the repository
# id but changes the owner part, so the deploy role trusts both owners until the first deploy from
# putgd; then remove patrick-hudson. Ids: `gh api users/patrick-hudson -q .id`,
# `gh api orgs/putgd -q .id`, `gh api repos/putgd/put.gd-site -q .id`.
variable "github_owner_ids" {
  description = "Numeric GitHub id of each account allowed to own the repository in its OIDC subject."
  type        = map(number)
  default = {
    "patrick-hudson" = 5728403
    "putgd"          = 368084315
  }
}

variable "github_repository_id" {
  description = "Numeric id of the GitHub repository; unchanged by the transfer."
  type        = number
  default     = 1426482917
}

variable "github_environment" {
  description = "GitHub Actions environment the deploy job runs in."
  type        = string
  default     = "production"
}

variable "pkg_domain" {
  description = "Host name the package repositories, update feed and Flatpak repo are served on."
  type        = string
  default     = "pkg.put.gd"
}

variable "pkg_bucket_name" {
  description = "Private bucket that holds the package repositories; only CloudFront reads it."
  type        = string
  default     = "putgd-pkg"
}

variable "tags" {
  description = "Tags on every resource."
  type        = map(string)
  default     = { project = "put.gd-site" }
}

variable "demo_domain" {
  description = "Link domain of the demo destination the site's screenshots upload to."
  type        = string
  default     = "demo.put.gd"
}

variable "demo_bucket_name" {
  description = "Private bucket behind demo.put.gd; only CloudFront reads it."
  type        = string
  default     = "putgd-demo"
}

variable "map_domain" {
  description = "Host name the put.gd-desktop surface map is served on."
  type        = string
  default     = "map.put.gd"
}

variable "map_bucket_name" {
  description = "Private bucket behind map.put.gd; only CloudFront reads it."
  type        = string
  default     = "putgd-map"
}

variable "desktop_repository_name" {
  description = "Name of the GitHub repository whose nightly workflow publishes the surface map."
  type        = string
  default     = "put.gd-desktop"
}

# The desktop repository moves from patrick-hudson to the putgd organization
# (put.gd-desktop #2554). A transfer keeps the repository id but changes the owner part of its
# immutable OIDC subject, so the map role trusts both owners until the first nightly from putgd
# publishes the map; then remove patrick-hudson. Ids: `gh api users/patrick-hudson -q .id`,
# `gh api orgs/putgd -q .id`.
variable "desktop_owner_ids" {
  description = "Numeric GitHub id of each account allowed to own the desktop repository in its OIDC subject."
  type        = map(number)
  default = {
    "patrick-hudson" = 5728403
    "putgd"          = 368084315
  }
}

# `gh api repos/patrick-hudson/put.gd-desktop -q .id`; unchanged by the transfer.
variable "desktop_repository_id" {
  description = "Numeric id of the desktop repository, for its immutable OIDC subject."
  type        = number
  default     = 1409524888
}

variable "gcs_domain" {
  description = "Link domain served by CloudFront in front of the public Google Cloud Storage bucket."
  type        = string
  default     = "gcs.put.gd"
}

variable "gcs_bucket_name" {
  description = "Public Google Cloud Storage bucket behind gcs.put.gd."
  type        = string
  default     = "gcs.put.gd"
}
