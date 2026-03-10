import { createContext, useContext, useState, useEffect } from "react";

const UserContext = createContext(null);

export function UserProvider({ children }) {
  // Initialise from localStorage so the email persists on page refresh
  const [userEmail, setUserEmail] = useState(
    () => localStorage.getItem("userEmail") || ""
  );

  // Keep localStorage in sync
  useEffect(() => {
    if (userEmail) localStorage.setItem("userEmail", userEmail);
    else localStorage.removeItem("userEmail");
  }, [userEmail]);

  const clearUser = () => setUserEmail("");

  return (
    <UserContext.Provider value={{ userEmail, setUserEmail, clearUser }}>
      {children}
    </UserContext.Provider>
  );
}

/** Call this anywhere in the app to get the current user's email. */
export function useUser() {
  const ctx = useContext(UserContext);
  if (!ctx) throw new Error("useUser must be used inside <UserProvider>");
  return ctx;
}
