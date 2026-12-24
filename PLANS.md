# Metropolis research plan

Record future ideas and decisions here. Earlier items have higher priority. Only category 1 is active; categories 2–4 stay parked until requested. Remove completed tasks.

## 1. Testbed and attack scripts — current focus

Expand one cell at a time, prioritizing credible packet timing, polling, and value-change patterns over physical process accuracy. Check images, wiring, routing, firewall permissions, and capture coverage. Retain syslog as research telemetry and Docker output as simulator diagnostics. See [README.md](README.md) for current capabilities.

Keep agent-authored blue-team results and future on-demand security reviews under [agent-blue](scripts/agent-blue/README.md). Make scenario reviews exploratory: test malware-inspired ATT&CK and applicable OWASP prompts against the selected testbed, with explicit catalog/boundary coverage and source-linked defender observables. Keep the REA investigation guide under [agent-red](scripts/agent-red/README.md).

### GNS3 tooling and cleanup

- [ ] Review the remaining 26-case gap in the 20% test-reduction target; retain primary regression checks.
- [ ] Coordinate log-collector and profile manifest writes, and report collector thread failures.
- [ ] Define a normal-traffic and capture-point matrix: endpoints, protocols, polling/cyclic rates, fault traffic, and local/routed links. Distinguish populated networks from declarations without devices.
- [ ] Investigate OPC UA startup and worker cleanup timeouts under coverage tracing; retain the existing subscription and certificate checks.
- [ ] Detect image, environment, and adapter drift when the builder reuses nodes; define how to report or reconcile it.
- [ ] Make the builder and lifecycle commands honor the selected `--dataset` consistently.
- [ ] Extend `protocol_profiles/` with register maps, MQTT topics, EtherNet/IP assemblies, service settings, and timing defaults. Validate against inventory and simulators; keep per-cell SCADA polling rates stable as targets grow.
- [ ] Add optional firewall-policy load/save and validation to `metropolis.topology`; make the GNS3 compiler consume that model.
- [ ] Consider automated image preparation and prerequisite checks on each compute, plus reproducible VyOS appliance setup.
- [ ] Consider explicit node placement across computes when capacity requires it; verify configuration, capture, and log attribution across them.

### Attack scripts — later

- [ ] Add scenarios for newly populated cells after normal traffic is established. Use `scripts/attacks/run.py`, user-selected launch timing, and attribution to the capture run ID.
- [ ] If needed, add a separate Merlin agent-origin attack-traffic scenario with a selected target and packet profile. The Gotham-inspired support sequence stops after inert transfer and `chmod`.
- [ ] Decide whether Mirai or Merlin needs real binaries for the intended research claims, and define isolation and evidence requirements before considering that work.

## 2. Data processing and model development — future

Build on existing PCAP extraction and cleaning when requested. Record feature, labeling, dataset, and model ideas here.

## 3. Experimentation, ablation, and model comparison — future

Record experiment designs, ablations, and model comparisons here when discussed.

The agent benchmark is planned in [metropolis-bench](https://github.com/kbrezinski/metropolis-bench/blob/main/PLANS.md).

## 4. Paper authoring — future

Keep paper objectives, questions, and writing in [PAPER_PLAN.md](docs/paper/PAPER_PLAN.md).

Synthetic evaluation figure summaries use central 95% empirical variation ranges across repeats, not confidence intervals for the mean. Noise settings remain uncalibrated pending measured repeat-level data.
