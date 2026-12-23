async function load() {
  const answer = await fetch("/orders");
  return answer.json();
}
