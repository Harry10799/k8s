# TODO 1: Add a terraform block with required_version >= 1.4.0
# TODO 2: Declare hashicorp/random with version constraint ~> 3.6

# TODO 3: Configure the random provider.

# TODO 4: Create random_pet.app_name
# Required arguments: length = 2, separator = "-"

# TODO 5: Create random_string.suffix
# Required arguments:
# length = 4
# special = false
# upper   = false
# lower   = true
# numeric = true

# TODO 6: Add outputs:
# app_name        -> random_pet.app_name.id
# app_suffix      -> random_string.suffix.result
# resource_summary -> object with app_name and app_suffix values
