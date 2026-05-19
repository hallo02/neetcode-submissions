class Solution:

    def encode(self, strs: List[str]) -> str:
        return "EMPTY" if strs == [] else "$!$".join(strs)

    def decode(self, s: str) -> List[str]:
        return [] if s == "EMPTY" else s.split("$!$")