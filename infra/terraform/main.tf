# Version corrigée : bucket privé et chiffré, SSH limité au réseau d'administration.

resource "aws_s3_bucket" "demo" {
  bucket = "devsecops-demo-bucket"
}

# Aucun accès public possible, quelle que soit l'ACL ou la politique.
resource "aws_s3_bucket_public_access_block" "demo" {
  bucket                  = aws_s3_bucket.demo.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "demo" {
  bucket = aws_s3_bucket.demo.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "aws:kms"
    }
  }
}

resource "aws_s3_bucket_versioning" "demo" {
  bucket = aws_s3_bucket.demo.id

  versioning_configuration {
    status = "Enabled"
  }
}

# SSH uniquement depuis le réseau d'administration (plage de documentation RFC 5737).
resource "aws_security_group" "ssh" {
  name        = "demo-ssh"
  description = "SSH depuis le reseau d'administration uniquement"

  ingress {
    description = "SSH administration"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["192.0.2.0/24"]
  }
}
