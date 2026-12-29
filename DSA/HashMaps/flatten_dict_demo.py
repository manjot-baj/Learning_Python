def flatten_dict(d, parent_key="", sep="."):
    items = {}
    for k, v in d.items():
        # Build the new key (e.g., "a" -> "a.b" -> "a.b.c")
        new_key = f"{parent_key}{sep}{k}" if parent_key else k

        if isinstance(v, dict) and v:  # Check if v is a non-empty dict
            # Recurse into the nested dictionary and merge results
            items.update(flatten_dict(v, new_key, sep=sep))
        else:
            # Base case: store the leaf value (or empty dict)
            items[new_key] = v

    return items


def flatten_dict_iterative(d, sep="."):
    result = {}
    # Stack holds tuples of (current_dict, parent_key)
    stack = [(d, "")]

    while stack:
        current_dict, parent_key = stack.pop()
        for k, v in current_dict.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k

            if isinstance(v, dict) and v:
                # Push the nested dict onto the stack to process later
                stack.append((v, new_key))
            else:
                result[new_key] = v

    return result


# Example
payload = {"a": {"b": 1, "c": {"d": 2, "e": 3}}, "f": 4, "empty": {}}

print(flatten_dict_iterative(payload))
# Output: {'f': 4, 'empty': {}, 'a.b': 1, 'a.c.d': 2, 'a.c.e': 3}

print(flatten_dict(payload))
# Output: {'a.b': 1, 'a.c.d': 2, 'a.c.e': 3, 'f': 4, 'empty': {}}
