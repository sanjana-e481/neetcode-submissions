class Solution {
    public String minWindow(String s, String t) {
        int n = s.length();

        if (t.length() > n) {
            return "";
        }

        HashMap<Character, Integer> map = new HashMap<>();

        for (char ch : t.toCharArray()) {
            map.put(ch, map.getOrDefault(ch, 0) + 1);
        }

        int requiredCount = t.length();

        int i = 0;
        int j = 0;

        int minWindowSize = Integer.MAX_VALUE;
        int start = 0;

        while (j < n) {

            char ch = s.charAt(j);

            if (map.getOrDefault(ch, 0) > 0) {
                requiredCount--;
            }

            map.put(ch, map.getOrDefault(ch, 0) - 1);

            while (requiredCount == 0) {

                int currentWindowSize = j - i + 1;

                if (currentWindowSize < minWindowSize) {
                    minWindowSize = currentWindowSize;
                    start = i;
                }

                char left = s.charAt(i);

                map.put(left, map.getOrDefault(left, 0) + 1);

                if (map.get(left) > 0) {
                    requiredCount++;
                }

                i++;
            }

            j++;
        }

        return minWindowSize == Integer.MAX_VALUE
                ? ""
                : s.substring(start, start + minWindowSize);
    }
}
