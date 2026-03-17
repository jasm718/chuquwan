export type CandidatePlan = {
  id: string;
  title: string;
  theme?: string | null;
  fit_reason?: string | null;
  recommended_mobility?: string | null;
  fallback_mobility?: string | null;
  area_or_route?: string | null;
  stops?: string[];
  estimated_total_duration?: string | null;
  estimated_budget?: string | null;
  estimated_one_way_travel_time?: string | null;
  walking_or_riding_load?: string | null;
  risk_flags?: string[];
  verified_facts?: string[];
  pending_confirmations?: string[];
};

export type ChatOption = {
  label: string;
  value: string;
};

export type NavigationResult = {
  session_id: string;
  plan_id?: string | null;
  destination: string;
  selected_plan_title?: string | null;
  url: string;
};

export type ChatResponse =
  | {
      kind: "question";
      question_goal: string;
      message: string;
      options?: ChatOption[];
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
      session?: Record<string, unknown>;
    };

export type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  content: string;
  options?: ChatOption[];
  plans?: CandidatePlan[];
  navigation?: NavigationResult;
};
