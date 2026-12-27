class Solution {
    public int lengthOfLongestSubstring(String s) {
        String str="";
        int max=0;
        for(int i=0;i<s.length();i++){
            char ch=s.charAt(i);
            if (str.contains(String.valueOf(ch))) {
                int index = str.indexOf(ch);
                str = str.substring(index + 1);
            }
                str+=ch;

            max=Math.max(max,str.length());
            
        }
        return max;
    }
}
