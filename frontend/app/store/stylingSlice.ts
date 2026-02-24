import { createSlice } from "@reduxjs/toolkit";

const stylingSlice = createSlice({
  name: "styling",
  initialState: { recommendation: null },
  reducers: {
    setRecommendation(state, action) {
      state.recommendation = action.payload;
    },
  },
});

export const { setRecommendation } = stylingSlice.actions;
export default stylingSlice.reducer;
