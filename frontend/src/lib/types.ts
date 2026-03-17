export type CandidatePlan = {
  id: string;
  title: string;
  theme?: string | null;
  fit_reason?: string | null;
  recommended_mobility?: string | null;
  area_or_route?: string | null;
  verified_facts?: string[];
  pending_confirmations?: string[];
};

export type ChatResponse =
  | {
      kind: "question";
      question_goal: string;
      message: string;
      user_id: string;
      session_id: string;
    }
  | {
      kind: "plans";
      question_goal: null;
      message: string;
      user_id: string;
      session_id: string;
      plans?: CandidatePlan[];
    };

export type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  content: string;
  plans?: CandidatePlan[];
};
