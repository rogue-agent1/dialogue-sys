#!/usr/bin/env python3
"""Branching dialogue tree system for games/interactive fiction."""
import sys

class DialogNode:
    def __init__(self, text, choices=None, action=None, condition=None):
        self.text, self.choices = text, choices or []
        self.action, self.condition = action, condition

class DialogSystem:
    def __init__(self):
        self.nodes = {}; self.variables = {}
    def add(self, name, node): self.nodes[name] = node
    def set_var(self, key, val): self.variables[key] = val
    def get_var(self, key, default=None): return self.variables.get(key, default)
    def run(self, start="start"):
        current = start; history = []
        while current and current in self.nodes:
            node = self.nodes[current]
            if node.condition and not node.condition(self): current = None; continue
            if node.action: node.action(self)
            history.append(node.text)
            available = [(text, target) for text, target, cond in 
                        [(c[0], c[1], c[2] if len(c)>2 else None) for c in node.choices]
                        if not cond or cond(self)]
            if not available: break
            # Auto-select first choice for demo
            choice_text, current = available[0]
            history.append(f"  > {choice_text}")
        return history

def main():
    ds = DialogSystem()
    ds.add("start", DialogNode("Welcome, traveler! What brings you here?", [
        ("I seek the treasure", "treasure"),
        ("Just passing through", "leave"),
        ("Tell me about this place", "info")]))
    ds.add("treasure", DialogNode("Ah, the treasure! It lies beyond the dark forest.", [
        ("I'm brave enough", "forest"),
        ("Maybe later", "leave")],
        action=lambda s: s.set_var("knows_treasure", True)))
    ds.add("info", DialogNode("This is the village of Eldara, gateway to adventure.", [
        ("Tell me about the treasure", "treasure"),
        ("Goodbye", "leave")]))
    ds.add("forest", DialogNode("You venture into the dark forest... and find gold! 🏆"))
    ds.add("leave", DialogNode("Safe travels, adventurer!"))
    history = ds.run()
    for line in history: print(f"  {line}")

if __name__ == "__main__": main()
