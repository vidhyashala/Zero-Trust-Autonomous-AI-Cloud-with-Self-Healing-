package main

import (
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"flag"
	"fmt"
	"log"
	"math"
	"net/http"
	"os"
	"time"
)

type Telemetry struct {
	AgentID   string   `json:"agent_id"`
	Scope     string   `json:"scope"`
	Signals   []string `json:"signals"`
	Entropy   float64  `json:"entropy"`
	Timestamp int64    `json:"timestamp"`
}

type SwarmVote struct {
	AgentID    string `json:"agent_id"`
	CommandID  string `json:"command_id"`
	Accept     bool   `json:"accept"`
	Rationale  string `json:"rationale"`
	Signature  string `json:"signature"`
	Expiration int64  `json:"expiration"`
}

func behavioralEntropy(events []string) float64 {
	if len(events) == 0 {
		return 0
	}
	counts := map[string]float64{}
	for _, event := range events {
		counts[event]++
	}
	entropy := 0.0
	for _, count := range counts {
		p := count / float64(len(events))
		entropy -= p * math.Log(p)
	}
	return entropy
}

func signVote(agentID, commandID string, expires int64) string {
	sum := sha256.Sum256([]byte(fmt.Sprintf("%s:%s:%d", agentID, commandID, expires)))
	return hex.EncodeToString(sum[:])
}

func vote(agentID, commandID string, ttl time.Duration) SwarmVote {
	expires := time.Now().Add(ttl).Unix()
	return SwarmVote{AgentID: agentID, CommandID: commandID, Accept: true, Rationale: "bounded defensive objective within TTL", Signature: signVote(agentID, commandID, expires), Expiration: expires}
}

func main() {
	agentID := flag.String("agent-id", hostname(), "defender agent identity")
	scope := flag.String("scope", "cluster", "defense scope")
	listen := flag.String("listen", ":9090", "HTTP listen address")
	flag.Parse()

	http.HandleFunc("/healthz", func(w http.ResponseWriter, r *http.Request) { _, _ = w.Write([]byte("ok")) })
	http.HandleFunc("/telemetry", func(w http.ResponseWriter, r *http.Request) {
		signals := []string{"process_baseline", "egress_baseline", "identity_baseline"}
		_ = json.NewEncoder(w).Encode(Telemetry{AgentID: *agentID, Scope: *scope, Signals: signals, Entropy: behavioralEntropy(signals), Timestamp: time.Now().Unix()})
	})
	http.HandleFunc("/vote", func(w http.ResponseWriter, r *http.Request) {
		commandID := r.URL.Query().Get("command_id")
		if commandID == "" {
			http.Error(w, "command_id required", http.StatusBadRequest)
			return
		}
		_ = json.NewEncoder(w).Encode(vote(*agentID, commandID, 5*time.Minute))
	})
	log.Printf("zt-aicshs defender %s listening on %s", *agentID, *listen)
	log.Fatal(http.ListenAndServe(*listen, nil))
}

func hostname() string {
	name, err := os.Hostname()
	if err != nil || name == "" {
		return "zt-agent"
	}
	return name
}
