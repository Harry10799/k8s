# TODO 1: Declare Terraform >= 1.4.0 and hashicorp/random
# with version constraint ~> 3.6.

terraform {
  required_version = ">=1.4.0"
  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~>3.6"
    }
  }
}

# TODO 2: Configure random provider aliases:
# primary and secondary.

provider "random" {
  alias = "primary"
}

provider "random" {
  alias = "secondary"
}

# TODO 3: Create random_pet.primary using random.primary.

resource "random_pet" "primary" {
  length    = 2
  separator = "-"
  provider  = random.primary
}

resource "random_pet" "secondary" {
  length    = 3
  separator = "-"
  provider  = random.secondary
}

# length = 2, separator = "-".

# TODO 4: Create random_pet.secondary using random.secondary.
# length = 3, separator = "-".

# TODO 5: Add outputs primary_name and secondary_name
# referencing their corresponding resource IDs.

output "primary_name" {
  value = random_pet.primary.id
}

output "secondary_name" {
  value = random_pet.secondary.id
}
