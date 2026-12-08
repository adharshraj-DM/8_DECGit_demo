def two_sum(nums, target):
	"""Return indices of two numbers whose sum equals target, or []."""
	seen = {}
	for index, value in enumerate(nums):
		complement = target - value
		if complement in seen:
			return [seen[complement], index]
		seen[value] = index
	return []
