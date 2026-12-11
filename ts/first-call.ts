// Your first LLM call in TypeScript: send one question, print the answer.
import "dotenv/config";
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const response = await ai.models.generateContent({
  model: "gemini-3.5-flash-lite",
  contents: "In one sentence, what does a forward deployed engineer do?",
});
console.log(response.text);
