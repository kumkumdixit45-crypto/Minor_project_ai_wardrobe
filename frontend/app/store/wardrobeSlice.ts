import { createSlice } from "@reduxjs/toolkit";

const wardrobeSlice = createSlice({
  name: "wardrobe",
  initialState: { items: [] },
  reducers: {
    setWardrobe(state, action) {
      state.items = action.payload;
    },
  },
});

export const { setWardrobe } = wardrobeSlice.actions;
export default wardrobeSlice.reducer;
