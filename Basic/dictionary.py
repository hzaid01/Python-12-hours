capitals = {
    "USA": "Washington, D.C.",
    "France": "Paris",
    "Japan": "Tokyo"
}
print(capitals.get("USA"))  # Returns "Washington, D.C."

capitals.update({"Germany": "Berlin"})
print(capitals)
capitals.pop("France")  # Removes the entry for France
print(capitals)
capitals.keys()  # Returns a view of all keys
