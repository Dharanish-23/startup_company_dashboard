import { useState } from "react";
import {
  Box, Typography, TextField, Button, CircularProgress,
  InputAdornment, Alert,
} from "@mui/material";
import EmailIcon from "@mui/icons-material/Email";
import RocketLaunchIcon from "@mui/icons-material/RocketLaunch";
import { useUser } from "../context/UserContext";
import Api from "../pages/api";

const EMAIL_REGEX = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;

export default function LoginGate() {
  const { setUserEmail } = useUser();
  const [email,   setEmail]   = useState("");
  const [error,   setError]   = useState("");
  const [loading, setLoading] = useState(false);

  const handleLogin = async () => {
    const trimmed = email.trim().toLowerCase();
    if (!EMAIL_REGEX.test(trimmed)) {
      setError("Please enter a valid email address.");
      return;
    }
    setLoading(true);
    setError("");
    try {
      // Check if profile exists for this email
      await Api.get(`/startup/by-email/${encodeURIComponent(trimmed)}`);
      // Profile found — log them in
      setUserEmail(trimmed);
    } catch (e) {
      if (e.response?.status === 404) {
        // No profile yet — still let them in so they can create one
        setUserEmail(trimmed);
      } else {
        setError("Server error. Please make sure the backend is running.");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box sx={{
      minHeight: "100vh",
      background: "linear-gradient(145deg, #1f4d3a 0%, #2e6b52 50%, #3d8a6a 100%)",
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      p: 2,
    }}>
      {/* Decorative circles */}
      <Box sx={{ position:"fixed", top:-80, right:-80, width:300, height:300, borderRadius:"50%", bgcolor:"rgba(255,255,255,0.05)" }}/>
      <Box sx={{ position:"fixed", bottom:-60, left:-60, width:250, height:250, borderRadius:"50%", bgcolor:"rgba(255,255,255,0.04)" }}/>

      <Box sx={{
        bgcolor: "#fff",
        borderRadius: 4,
        p: { xs: 3, md: 5 },
        width: "100%",
        maxWidth: 440,
        boxShadow: "0 20px 60px rgba(0,0,0,0.25)",
        position: "relative",
        zIndex: 1,
      }}>
        {/* Logo / Brand */}
        <Box display="flex" flexDirection="column" alignItems="center" mb={4}>
          <Box sx={{
            bgcolor: "#1f4d3a",
            borderRadius: "16px",
            p: "14px 18px",
            display: "inline-flex",
            alignItems: "center",
            gap: 1,
            mb: 2,
          }}>
            <RocketLaunchIcon sx={{ color: "#fff", fontSize: 26 }}/>
            <Typography sx={{ color: "#fff", fontWeight: 800, fontSize: "1.1rem", letterSpacing: 0.5 }}>
              StartupDash
            </Typography>
          </Box>
          <Typography sx={{ fontWeight: 800, fontSize: "1.4rem", color: "#1f4d3a", textAlign: "center" }}>
            Welcome Back
          </Typography>
          <Typography variant="body2" color="text.secondary" textAlign="center" mt={0.5}>
            Enter your Gmail to access your dashboard
          </Typography>
        </Box>

        {/* Email input */}
        <TextField
          fullWidth
          label="Gmail Address"
          placeholder="yourname@gmail.com"
          value={email}
          onChange={e => { setEmail(e.target.value); setError(""); }}
          onKeyDown={e => e.key === "Enter" && handleLogin()}
          error={!!error}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <EmailIcon sx={{ color: "#1f4d3a", fontSize: 20 }}/>
              </InputAdornment>
            ),
          }}
          sx={{
            mb: 1.5,
            "& .MuiOutlinedInput-root": {
              borderRadius: 2,
              "&.Mui-focused fieldset": { borderColor: "#1f4d3a" },
            },
            "& .MuiInputLabel-root.Mui-focused": { color: "#1f4d3a" },
          }}
        />

        {error && (
          <Alert severity="error" sx={{ mb: 2, borderRadius: 2, fontSize: "0.82rem" }}>
            {error}
          </Alert>
        )}

        <Button
          fullWidth
          variant="contained"
          size="large"
          onClick={handleLogin}
          disabled={loading}
          sx={{
            bgcolor: "#1f4d3a",
            borderRadius: 2,
            fontWeight: 700,
            fontSize: "0.95rem",
            py: 1.5,
            textTransform: "none",
            "&:hover": { bgcolor: "#173b2d" },
            "&:disabled": { bgcolor: "#ccc" },
          }}
        >
          {loading ? <CircularProgress size={22} sx={{ color: "#fff" }}/> : "Enter Dashboard"}
        </Button>

        <Typography variant="caption" color="text.secondary" display="block" textAlign="center" mt={2}>
          New user? Enter your email and go to <b>Profile</b> to set up your startup.
        </Typography>
      </Box>
    </Box>
  );
}
