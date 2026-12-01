# [CAS IaC] Terraform volontairement mal configuré. Jamais appliqué :
# aucun provider n'est configuré avec des identifiants réels.

resource "aws_s3_bucket" "demo" {
  bucket = "devsecops-demo-bucket"
}

# Bucket lisible publiquement
resource "aws_s3_bucket_acl" "demo" {
  bucket = aws_s3_bucket.demo.id
  acl    = "public-read"
}

# SSH ouvert sur tout Internet
resource "aws_security_group" "ssh" {
  name        = "demo-ssh"
  description = "Demo SSH"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
