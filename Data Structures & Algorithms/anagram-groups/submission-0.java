class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        HashMap<String, List<String>> map = new HashMap<>();
        for(String word:strs){
            char ch[]=word.toCharArray();
            Arrays.sort(ch);
            String srt = new String(ch);
            if(!map.containsKey(srt)){
                map.put(srt,new ArrayList<>());
            }
            map.get(srt).add(word);
        }
        return new ArrayList<>(map.values());
    }
}
