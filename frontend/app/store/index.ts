import { configureStore } from "@reduxjs/toolkit";
import userReducer from "./userSlice";
import wardrobeReducer from "./wardrobeSlice";
import stylingReducer from "./stylingSlice";

export const store = configureStore({
  reducer: {
    user: userReducer,
    wardrobe: wardrobeReducer,
    styling: stylingReducer,
  },
});

export type RootState = ReturnType<typeof store.getState>;
