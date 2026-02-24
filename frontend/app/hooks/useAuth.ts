import { useSelector } from "react-redux";
import { RootState } from "../store";

export function useAuth() {
  const email = useSelector((state: RootState) => state.user.email);
  return { email, isAuthenticated: !!email };
}
