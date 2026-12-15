class Solution {
public:
    vector<int> replaceElements(vector<int>& arr) {
        vector<int> result(arr.size());
        int high,temp=-1;
        for(int i = arr.size()-1;i>=0;i--){
            high = arr[i];            
            result[i]=temp;
            temp = max(high,temp);
        }
        return result;
    }
};