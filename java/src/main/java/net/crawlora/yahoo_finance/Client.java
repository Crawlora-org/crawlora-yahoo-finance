package net.crawlora.yahoo_finance;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Yahoo Finance endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 39;
    public static final List<String> OPERATION_IDS = List.of(
            "yahoo-finance-calendar",
            "yahoo-finance-calendars",
            "yahoo-finance-download",
            "yahoo-finance-industries",
            "yahoo-finance-industry",
            "yahoo-finance-lookup",
            "yahoo-finance-market-status",
            "yahoo-finance-market-summary",
            "yahoo-finance-screener",
            "yahoo-finance-screener-custom",
            "yahoo-finance-screeners",
            "yahoo-finance-search",
            "yahoo-finance-sector",
            "yahoo-finance-sectors",
            "yahoo-finance-ticker-actions",
            "yahoo-finance-ticker-analysts",
            "yahoo-finance-ticker-calendar",
            "yahoo-finance-ticker-capital-gains",
            "yahoo-finance-ticker-dividends",
            "yahoo-finance-ticker-earnings",
            "yahoo-finance-ticker-earnings-dates",
            "yahoo-finance-ticker-financials",
            "yahoo-finance-ticker-funds",
            "yahoo-finance-ticker-history",
            "yahoo-finance-ticker-history-metadata",
            "yahoo-finance-ticker-holders",
            "yahoo-finance-ticker-info",
            "yahoo-finance-ticker-isin",
            "yahoo-finance-ticker-news",
            "yahoo-finance-ticker-options",
            "yahoo-finance-ticker-options-expiration",
            "yahoo-finance-ticker-quote",
            "yahoo-finance-ticker-sec-filings",
            "yahoo-finance-ticker-shares",
            "yahoo-finance-ticker-shares-full",
            "yahoo-finance-ticker-splits",
            "yahoo-finance-ticker-sustainability",
            "yahoo-finance-ticker-valuation",
            "yahoo-finance-trending"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("yahoo-finance-calendars", new Operation("yahoo-finance-calendars", "GET", "/yahoo-finance/calendars", Map.of(), List.of("application/json")));
        operations.put("yahoo-finance-calendar", new Operation("yahoo-finance-calendar", "GET", "/yahoo-finance/calendars/{type}", Map.ofEntries(Map.entry("type", new Param("type", "path", true, "string", List.of("earnings", "ipo", "economic-events", "splits"), "csv")), Map.entry("start", new Param("start", "query", false, "string", List.of(), "csv")), Map.entry("end", new Param("end", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("market_cap", new Param("market_cap", "query", false, "number", List.of(), "csv")), Map.entry("filter_most_active", new Param("filter_most_active", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-download", new Operation("yahoo-finance-download", "POST", "/yahoo-finance/download", Map.of(), List.of("application/json"), "request"));
        operations.put("yahoo-finance-industries", new Operation("yahoo-finance-industries", "GET", "/yahoo-finance/industries", Map.of(), List.of("application/json")));
        operations.put("yahoo-finance-industry", new Operation("yahoo-finance-industry", "GET", "/yahoo-finance/industries/{key}", Map.ofEntries(Map.entry("key", new Param("key", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-lookup", new Operation("yahoo-finance-lookup", "GET", "/yahoo-finance/lookup", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("all", "equity", "etf", "mutualfund", "index", "future", "currency", "cryptocurrency"), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-market-status", new Operation("yahoo-finance-market-status", "GET", "/yahoo-finance/market/{market}/status", Map.ofEntries(Map.entry("market", new Param("market", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-market-summary", new Operation("yahoo-finance-market-summary", "GET", "/yahoo-finance/market/{market}/summary", Map.ofEntries(Map.entry("market", new Param("market", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-screener-custom", new Operation("yahoo-finance-screener-custom", "POST", "/yahoo-finance/screener", Map.of(), List.of("application/json"), "request"));
        operations.put("yahoo-finance-screener", new Operation("yahoo-finance-screener", "GET", "/yahoo-finance/screener/{id}", Map.ofEntries(Map.entry("id", new Param("id", "path", true, "string", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("sort_field", new Param("sort_field", "query", false, "string", List.of(), "csv")), Map.entry("sort_asc", new Param("sort_asc", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-screeners", new Operation("yahoo-finance-screeners", "GET", "/yahoo-finance/screeners", Map.of(), List.of("application/json")));
        operations.put("yahoo-finance-search", new Operation("yahoo-finance-search", "GET", "/yahoo-finance/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("quotes_count", new Param("quotes_count", "query", false, "integer", List.of(), "csv")), Map.entry("news_count", new Param("news_count", "query", false, "integer", List.of(), "csv")), Map.entry("lists_count", new Param("lists_count", "query", false, "integer", List.of(), "csv")), Map.entry("include_research", new Param("include_research", "query", false, "boolean", List.of(), "csv")), Map.entry("enable_fuzzy_query", new Param("enable_fuzzy_query", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-sectors", new Operation("yahoo-finance-sectors", "GET", "/yahoo-finance/sectors", Map.of(), List.of("application/json")));
        operations.put("yahoo-finance-sector", new Operation("yahoo-finance-sector", "GET", "/yahoo-finance/sectors/{key}", Map.ofEntries(Map.entry("key", new Param("key", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-actions", new Operation("yahoo-finance-ticker-actions", "GET", "/yahoo-finance/ticker/{symbol}/actions", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-analysts", new Operation("yahoo-finance-ticker-analysts", "GET", "/yahoo-finance/ticker/{symbol}/analysts", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-calendar", new Operation("yahoo-finance-ticker-calendar", "GET", "/yahoo-finance/ticker/{symbol}/calendar", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-capital-gains", new Operation("yahoo-finance-ticker-capital-gains", "GET", "/yahoo-finance/ticker/{symbol}/capital-gains", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-dividends", new Operation("yahoo-finance-ticker-dividends", "GET", "/yahoo-finance/ticker/{symbol}/dividends", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-earnings", new Operation("yahoo-finance-ticker-earnings", "GET", "/yahoo-finance/ticker/{symbol}/earnings", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-earnings-dates", new Operation("yahoo-finance-ticker-earnings-dates", "GET", "/yahoo-finance/ticker/{symbol}/earnings-dates", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-financials", new Operation("yahoo-finance-ticker-financials", "GET", "/yahoo-finance/ticker/{symbol}/financials", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv")), Map.entry("statement", new Param("statement", "query", false, "string", List.of("income", "income-statement", "balance-sheet", "balance", "cash-flow", "cashflow"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("annual", "quarterly", "trailing"), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-funds", new Operation("yahoo-finance-ticker-funds", "GET", "/yahoo-finance/ticker/{symbol}/funds", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-history", new Operation("yahoo-finance-ticker-history", "GET", "/yahoo-finance/ticker/{symbol}/history", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "string", List.of(), "csv")), Map.entry("end", new Param("end", "query", false, "string", List.of(), "csv")), Map.entry("interval", new Param("interval", "query", false, "string", List.of(), "csv")), Map.entry("include_prepost", new Param("include_prepost", "query", false, "boolean", List.of(), "csv")), Map.entry("include_actions", new Param("include_actions", "query", false, "boolean", List.of(), "csv")), Map.entry("auto_adjust", new Param("auto_adjust", "query", false, "boolean", List.of(), "csv")), Map.entry("back_adjust", new Param("back_adjust", "query", false, "boolean", List.of(), "csv")), Map.entry("keepna", new Param("keepna", "query", false, "boolean", List.of(), "csv")), Map.entry("rounding", new Param("rounding", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-history-metadata", new Operation("yahoo-finance-ticker-history-metadata", "GET", "/yahoo-finance/ticker/{symbol}/history-metadata", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-holders", new Operation("yahoo-finance-ticker-holders", "GET", "/yahoo-finance/ticker/{symbol}/holders", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-info", new Operation("yahoo-finance-ticker-info", "GET", "/yahoo-finance/ticker/{symbol}/info", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-isin", new Operation("yahoo-finance-ticker-isin", "GET", "/yahoo-finance/ticker/{symbol}/isin", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-news", new Operation("yahoo-finance-ticker-news", "GET", "/yahoo-finance/ticker/{symbol}/news", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("tab", new Param("tab", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-options", new Operation("yahoo-finance-ticker-options", "GET", "/yahoo-finance/ticker/{symbol}/options", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-options-expiration", new Operation("yahoo-finance-ticker-options-expiration", "GET", "/yahoo-finance/ticker/{symbol}/options/{expiration}", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv")), Map.entry("expiration", new Param("expiration", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-quote", new Operation("yahoo-finance-ticker-quote", "GET", "/yahoo-finance/ticker/{symbol}/quote", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-sec-filings", new Operation("yahoo-finance-ticker-sec-filings", "GET", "/yahoo-finance/ticker/{symbol}/sec-filings", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-shares", new Operation("yahoo-finance-ticker-shares", "GET", "/yahoo-finance/ticker/{symbol}/shares", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-shares-full", new Operation("yahoo-finance-ticker-shares-full", "GET", "/yahoo-finance/ticker/{symbol}/shares-full", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "string", List.of(), "csv")), Map.entry("end", new Param("end", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-splits", new Operation("yahoo-finance-ticker-splits", "GET", "/yahoo-finance/ticker/{symbol}/splits", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-sustainability", new Operation("yahoo-finance-ticker-sustainability", "GET", "/yahoo-finance/ticker/{symbol}/sustainability", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-ticker-valuation", new Operation("yahoo-finance-ticker-valuation", "GET", "/yahoo-finance/ticker/{symbol}/valuation", Map.ofEntries(Map.entry("symbol", new Param("symbol", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-finance-trending", new Operation("yahoo-finance-trending", "GET", "/yahoo-finance/trending/{region}", Map.ofEntries(Map.entry("region", new Param("region", "path", true, "string", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Yahoo Finance operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object calendars(Map<String, ?> params) { return request("yahoo-finance-calendars", params); }
    public Object calendar(Map<String, ?> params) { return request("yahoo-finance-calendar", params); }
    public Object download(Map<String, ?> params) { return request("yahoo-finance-download", params); }
    public Object industries(Map<String, ?> params) { return request("yahoo-finance-industries", params); }
    public Object industry(Map<String, ?> params) { return request("yahoo-finance-industry", params); }
    public Object lookup(Map<String, ?> params) { return request("yahoo-finance-lookup", params); }
    public Object marketStatus(Map<String, ?> params) { return request("yahoo-finance-market-status", params); }
    public Object marketSummary(Map<String, ?> params) { return request("yahoo-finance-market-summary", params); }
    public Object screenerCustom(Map<String, ?> params) { return request("yahoo-finance-screener-custom", params); }
    public Object screener(Map<String, ?> params) { return request("yahoo-finance-screener", params); }
    public Object screeners(Map<String, ?> params) { return request("yahoo-finance-screeners", params); }
    public Object search(Map<String, ?> params) { return request("yahoo-finance-search", params); }
    public Object sectors(Map<String, ?> params) { return request("yahoo-finance-sectors", params); }
    public Object sector(Map<String, ?> params) { return request("yahoo-finance-sector", params); }
    public Object tickerActions(Map<String, ?> params) { return request("yahoo-finance-ticker-actions", params); }
    public Object tickerAnalysts(Map<String, ?> params) { return request("yahoo-finance-ticker-analysts", params); }
    public Object tickerCalendar(Map<String, ?> params) { return request("yahoo-finance-ticker-calendar", params); }
    public Object tickerCapitalGains(Map<String, ?> params) { return request("yahoo-finance-ticker-capital-gains", params); }
    public Object tickerDividends(Map<String, ?> params) { return request("yahoo-finance-ticker-dividends", params); }
    public Object tickerEarnings(Map<String, ?> params) { return request("yahoo-finance-ticker-earnings", params); }
    public Object tickerEarningsDates(Map<String, ?> params) { return request("yahoo-finance-ticker-earnings-dates", params); }
    public Object tickerFinancials(Map<String, ?> params) { return request("yahoo-finance-ticker-financials", params); }
    public Object tickerFunds(Map<String, ?> params) { return request("yahoo-finance-ticker-funds", params); }
    public Object tickerHistory(Map<String, ?> params) { return request("yahoo-finance-ticker-history", params); }
    public Object tickerHistoryMetadata(Map<String, ?> params) { return request("yahoo-finance-ticker-history-metadata", params); }
    public Object tickerHolders(Map<String, ?> params) { return request("yahoo-finance-ticker-holders", params); }
    public Object tickerInfo(Map<String, ?> params) { return request("yahoo-finance-ticker-info", params); }
    public Object tickerIsin(Map<String, ?> params) { return request("yahoo-finance-ticker-isin", params); }
    public Object tickerNews(Map<String, ?> params) { return request("yahoo-finance-ticker-news", params); }
    public Object tickerOptions(Map<String, ?> params) { return request("yahoo-finance-ticker-options", params); }
    public Object tickerOptionsExpiration(Map<String, ?> params) { return request("yahoo-finance-ticker-options-expiration", params); }
    public Object tickerQuote(Map<String, ?> params) { return request("yahoo-finance-ticker-quote", params); }
    public Object tickerSecFilings(Map<String, ?> params) { return request("yahoo-finance-ticker-sec-filings", params); }
    public Object tickerShares(Map<String, ?> params) { return request("yahoo-finance-ticker-shares", params); }
    public Object tickerSharesFull(Map<String, ?> params) { return request("yahoo-finance-ticker-shares-full", params); }
    public Object tickerSplits(Map<String, ?> params) { return request("yahoo-finance-ticker-splits", params); }
    public Object tickerSustainability(Map<String, ?> params) { return request("yahoo-finance-ticker-sustainability", params); }
    public Object tickerValuation(Map<String, ?> params) { return request("yahoo-finance-ticker-valuation", params); }
    public Object trending(Map<String, ?> params) { return request("yahoo-finance-trending", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
