import sys

try:
  print("Systme")
  sys.exit(0)
except SystemExit as e:
  print("System exit Caught...")

finally:
  print("operation done")