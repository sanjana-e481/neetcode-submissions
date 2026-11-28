class Solution {
    public boolean checkInclusion(String s1, String s2) {
        if (s2.length() < s1.length()) {
            return false;
        }
        
        int l = 0;

        int[] count1 = new int[26];
        int[] count2 = new int[26];

        for (char c: s1.toCharArray()) {
            count1[c - 'a']++;
        }

        for (int i = 0; i < s1.length(); i++) {
            count2[s2.charAt(i) - 'a']++;
        }

        for (int r = s1.length(); r < s2.length(); r++) {
            if (Arrays.equals(count1, count2)) {
                return true;
            }

            count2[s2.charAt(r) - 'a']++;
            count2[s2.charAt(l++) - 'a']--;
        }

        return Arrays.equals(count1, count2);
    }
}
