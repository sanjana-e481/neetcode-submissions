class Solution {
    /**
     * @param {number[][]} matrix
     * @param {number} target
     * @return {boolean}
     */
    searchMatrix(matrix, target) {
        let low = 0;
        let high = (matrix.length * matrix[0].length) - 1;
        let colLength = matrix[0].length;


        while(low<=high){
            const mid = low + Math.floor((high-low)/2);
        console.log("low", low, "high", high, "mid", mid)
            const row = Math.floor(mid/colLength);
            const col = mid%colLength;
            if(matrix[row][col]>target){
                high = mid - 1;
            }else if(matrix[row][col]<target){
                low = mid + 1;
            }else{
                return true;
            }
        }

        return false;
    }
}
