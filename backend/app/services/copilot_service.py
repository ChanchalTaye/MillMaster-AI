import random


class CopilotService:
    @staticmethod
    def query(question: str):
        # Professional Hackathon Rule-Engine
        q = question.lower()
        
        if "steam" in q or "pressure" in q:
            analysis = "Steam pressure is fluctuating due to a slight variations in the boiler feed-water temperature. System has biased the control loop to prevent safety relief valve activation."
            rec = "Verify PT-402 sensor calibration."
        elif "pol" in q or "quality" in q:
            analysis = "Current Pol% is slightly declining. The AI predicts this is due to the CO-86032 variety batch currently entering the mill."
            rec = "Increase imbibition water temperature by 2 degrees."
        elif "vibration" in q or "manual" in q:
            analysis = "Machine vibration in Milling Unit 2 triggered an AI confidence drop. The system switched to semi-autonomous mode for safety."
            rec = "Inspect mechanical coupling on Mill-2."
        else:
            analysis = "The system is currently operating within 92% of the defined efficiency envelope. No critical deviations detected in the last 15 minutes."
            rec = "Continue standard monitoring."

        return {
            "analysis": analysis,
            "confidence": random.randint(88, 97),
            "recommended_action": rec
        }
